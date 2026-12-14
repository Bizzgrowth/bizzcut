/**
 * Marks: what a body can give way to (the three dots of a thinking bot, the exclamation mark of
 * a blocked one). A mark is a value: an id and a function that lays its parts out about its own
 * centre. A pose names the marks it shows and how far the body has given way to each (see Pose
 * in motion.ts); effects.ts places them on the body and grows them in.
 */
export interface Box {
    x: number;
    y: number;
    w: number;
    h: number;
}
/** One part of a mark: a fixed outline about its own centre, and where that centre is this frame. */
export interface MarkPart {
    /**
     * Stable name of the outline, e.g. "dot": it names the outline's path in a frame. Keep an
     * outline as it is from frame to frame and move the part with `x`, `y`, `turn` and `scale`: a
     * live renderer keeps what it builds per outline (a material, a whole model of it).
     */
    shape: string;
    d: string;
    box: Box;
    /** Centre, viewBox units, then a rotation about the mark's centre (radians) and a scale about the part's own. */
    x: number;
    y: number;
    turn: number;
    scale: number;
    /**
     * The outline is a circle or an upright capsule that fills `box`. A material (fluffy, glass)
     * draws such a part from a ready ball; for any other outline it builds a model in the
     * outline's shape, once per outline.
     */
    round?: boolean;
}
/** What a mark is laid out from. */
export interface MarkContext {
    /** The length every mark is sized in, viewBox units: a share of the body's smaller side. */
    unit: number;
    /** The animation clock, seconds, offset per avatar so several marks on a page do not move together. 0 when `still`. */
    time: number;
    /** Hold the mark at rest (reduced motion). */
    still: boolean;
}
/** @experimental With states of a host's own (see AvatarStateDefinition): the shape of a mark may change in a minor release. */
export interface AvatarMark {
    /** Names the mark; a pose lists its marks in the order of their ids. */
    id: string;
    /** The mark's parts fully grown, with `x` and `y` measured from the mark's centre. */
    parts(ctx: MarkContext): MarkPart[];
}
/** A mark in a pose, and how far the body has given way to it, 0..1. */
export interface PoseMark {
    mark: AvatarMark;
    weight: number;
}
export declare const circle: (r: number) => string;
export declare const capsule: (w: number, h: number) => string;
/** The exclamation mark: it jumps and shakes every couple of seconds. */
export declare const BANG: AvatarMark;
/** The three dots: they take turns hopping. */
export declare const DOTS: AvatarMark;
/**
 * The marks of a pose part way between two, each weight mixed (a mark only one side shows counts
 * as 0 on the other), in the order of their ids so the result does not depend on which side came
 * first. A mark that has gone altogether is left out.
 */
export declare function blendMarks(a: readonly PoseMark[], b: readonly PoseMark[], mix: (x: number, y: number) => number): PoseMark[];
/**
 * The marks a state's pose gave, as a pose holds them: one per id, in the order of their ids,
 * each weight within 0..1. An entry that is not a mark with a weight that counts is left out.
 */
export declare function poseMarks(given: unknown): PoseMark[];
/**
 * The parts a mark laid out, as the renderer can draw them. A mark is a host's code, as a state's
 * pose is: an entry that is no part (no name, no outline, no box of some size) is left out, and a
 * place, turn or scale that is not a finite number is that of a part at rest in the mark's centre
 * (0, 0, no turn, full size), so a slip in one field cannot put NaN into a frame or throw.
 */
export declare function markPartsOf(given: unknown): MarkPart[];
//# sourceMappingURL=marks.d.ts.map