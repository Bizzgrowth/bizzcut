/**
 * Deterministic pose model. A pose is a pure function of (seed, time, state,
 * mood, gaze, reducedMotion): no wall clock, no Math.random, so any frame can
 * be reproduced exactly (tests, SSR, scrubbing).
 */
import { type PoseMark } from './marks.ts';
import type { AvatarMood, AvatarMotion, AvatarMotionBlend, AvatarState } from './types.ts';
/**
 * How the eyes are drawn, as numbers that blend: any two looks mix into a shape in between, so
 * the eyes morph from one to the other (see eyes.ts).
 */
export interface EyeLook {
    /** 0 = the plain pill, 1 = the happy arc. */
    arc: number;
    /** 0 = the plain pill, 1 = the flat slit of a waiting bot. Never more than `1 - arc`. */
    slit: number;
}
export interface Pose {
    /** View rotation in radians: yaw turns about the vertical axis, pitch about the horizontal. */
    yaw: number;
    pitch: number;
    /** In-plane rotation, degrees. */
    roll: number;
    /** Vertical offset (negative = up), viewBox units. */
    lift: number;
    /** Squash and stretch about the base of the body. */
    sx: number;
    sy: number;
    /** Eye look direction, -1..1 per axis. */
    gazeX: number;
    gazeY: number;
    /** 0 = open, 1 = fully closed. */
    blink: number;
    /** Extra lid narrowing per eye, 0..1. */
    squintL: number;
    squintR: number;
    eyes: EyeLook;
    /** Presence of the ribbons that circle the body: 0..1 draws them out and back in. */
    ribbons: number;
    /** Which layout the ribbons take: 0 a working turn's one hoop, 1 a celebration's cage of three. */
    cage: number;
    /**
     * How far the body's turn has carried the ribbons round, radians, signed and not wrapped: each
     * ribbon goes its own share of it, so a whole turn more does not put them back where they were.
     */
    sweep: number;
    /**
     * The marks the body gives way to (see marks.ts), each with how far it has, 0..1: a state shows
     * one, and a pose on the way from one state to another may show two. In the order of their ids.
     */
    marks: readonly PoseMark[];
}
/** Every state and mood, in the order hosts list them. */
export declare const STATES: readonly AvatarState[];
export declare const MOODS: readonly AvatarMood[];
export declare function isState(value: unknown): value is AvatarState;
export declare function isMood(value: unknown): value is AvatarMood;
/**
 * The state and mood to show, from values that may come from anywhere (a stored look, a link):
 * a state is one of the six by name, and anything else is `idle`. `motion` is the single option
 * that came before them: `thinking` is a state, `happy` a mood. An explicit `state` or `mood`
 * wins over it.
 */
export declare function resolveLook(given: {
    state?: unknown;
    mood?: unknown;
    motion?: unknown;
}): {
    state: AvatarState;
    mood: AvatarMood;
};
/** Resting view: turned a little and seen a little from above, so the volume reads without dominating. */
export declare const BASE_YAW = -0.3;
export declare const BASE_PITCH = 0.2;
/**
 * Following a look target: the body turns toward it by up to these angles
 * (radians, at full deflection) and the eyes use this share of their small
 * range, so the whole character looks rather than the eyes sliding alone.
 */
export declare const LOOK_YAW = 0.32;
export declare const LOOK_PITCH = 0.18;
export declare const LOOK_EYES = 0.7;
export declare function hashString(s: string): number;
/** Stateless hash noise in [0, 1). */
export declare function noise(seed: number, n: number): number;
/** Blink closure 0..1: one blink per ~4.2 s slot at a seeded offset, sometimes a double blink. */
export declare function blinkAt(seed: number, t: number): number;
/** Idle eye wander: short holds between quick saccades, centered more often than not. */
export declare function wanderAt(seed: number, t: number): [number, number];
export interface PoseInput {
    seed: number;
    time: number;
    state?: AvatarState | AvatarStateDefinition;
    mood?: AvatarMood;
    /** @deprecated Use `state` and `mood`; they win when given. */
    motion?: AvatarMotion;
    /** Seconds since `state` began: `done` celebrates from then on. Without it the state is at rest. */
    stateAge?: number;
    /** Look target, -1..1 per axis (x right, y down); `weight` 0..1 fades it in over the idle pose (default 1). */
    gaze?: {
        x: number;
        y: number;
        weight?: number;
    };
    reducedMotion: boolean;
    /** Extra view rotation in radians (e.g. from drag-to-turn), added to the resting view. */
    view?: {
        yaw: number;
        pitch: number;
    };
    /** Easing in from what was shown before (see blendPoses). */
    blend?: AvatarMotionBlend;
}
/**
 * Pose part way from `a` to `b`, both taken at the same moment so either side's motion keeps
 * running. Everything is a number, the eyes' look included, so eyes morph from one shape to the
 * next and a body gives way to a mark (and back) part by part.
 */
export declare function blendPoses(a: Pose, b: Pose, t: number): Pose;
export declare function computePose(input: PoseInput): Pose;
/**
 * Done celebrates in cycles, timed as PR #14 measured the Grok Bot demo: the ribbons go round
 * DONE_SWEEPS times while the body turns DONE_SWEEPS / 3 times (see celebration), then they draw
 * back in and the bot rests. DONE_TURN_S covers the turn and the drawing in. A cycle lasts
 * DONE_CYCLE_S or up to a seventh longer, differently for each avatar, so several done bots on a
 * page drift apart instead of turning together.
 */
export declare const DONE_TURN_S = 3.87;
export declare const DONE_CYCLE_S = 6.2;
/** What a state works its pose out from. */
export interface StateContext {
    /** The avatar's own seed, for noise that differs from one avatar to the next. */
    seed: number;
    /** The animation clock as given, seconds. */
    time: number;
    /** The clock offset per avatar, so several on a page do not move in lockstep; 0 under reduced motion. */
    t: number;
    /** Seconds since the state began, where the host gave it (see PoseInput.stateAge). */
    stateAge: number | undefined;
    mood: AvatarMood;
    reducedMotion: boolean;
    /** 1, or 0 under reduced motion: a factor for motion that should stop. */
    live: number;
    /** How much of its idle turning the body keeps: less while it attends to a look target. */
    sway: number;
    /** A sine of this period (seconds) on the clock; 0 under reduced motion. */
    wave(period: number, phase?: number): number;
    /** The pose a state starts from: the resting view, eyes open and shaped by the mood, no ribbons or marks. */
    base: Pose;
    /**
     * The calm pose of a bot with nothing to do, for a state that keeps the body: it breathes,
     * sways, blinks and looks around. `pace` stretches its periods (default 1; `done` rests at 1.25).
     */
    rest(pace?: number): Pose;
}
/**
 * A state: what the bot does while it is in it, as a pose for each moment. The six of
 * AvatarState are definitions (see stateDefinition), and a host can pass one of its own wherever
 * a state is taken.
 *
 * @experimental A definition of a host's own is written against Pose and StateContext, the
 * renderer's own model of a pose. Fields of either may be renamed or removed in a minor release
 * while this settles; the six names are not affected.
 */
export interface AvatarStateDefinition {
    /**
     * Names the state. Two definitions with one id are the same state: changing between them is
     * not a change of state, so nothing eases and the state's age runs on.
     */
    id: string;
    /**
     * The pose at one moment: what differs from the context's `base`. A pure function of the
     * context, so a frame can be drawn again exactly. Under `reducedMotion` it returns a pose that
     * holds still. The look target and the view are applied on top.
     */
    pose(ctx: StateContext): Partial<Pose>;
    /**
     * The age the state has when an avatar mounts in it, seconds (default 0: it starts afresh).
     * `done` mounts past its celebration, as if it had just finished.
     */
    startAge?: number;
}
export declare function isStateDefinition(value: unknown): value is AvatarStateDefinition;
/** The definition of a state: one of the six by name, or the host's own as it is. */
export declare function stateDefinition(state: AvatarState | AvatarStateDefinition): AvatarStateDefinition;
/** What names a state: two states with one id are the same state. */
export declare function stateId(state: AvatarState | AvatarStateDefinition): string;
/**
 * The state and mood to show, where the state may be a definition of the host's own. Anything
 * else resolves as in resolveLook.
 */
export declare function lookOf(given: {
    state?: unknown;
    mood?: unknown;
    motion?: unknown;
}): {
    state: AvatarState | AvatarStateDefinition;
    mood: AvatarMood;
};
//# sourceMappingURL=motion.d.ts.map