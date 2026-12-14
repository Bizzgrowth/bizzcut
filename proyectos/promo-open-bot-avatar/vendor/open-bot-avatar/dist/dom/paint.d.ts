import type { AvatarFrame, LiveTransform, Matrix, SurfaceEye, ViewBasis } from '../render.ts';
import type { AvatarDefinition } from '../types.ts';
import type { Volume } from '../volume.ts';
import { type AvatarMaterial, type CanvasMaterial } from './materials/material.ts';
/** A square in viewBox units. */
export interface Square {
    x: number;
    y: number;
    size: number;
}
/** An axis-aligned box in viewBox units; empty when x0 > x1. */
export interface Bounds {
    x0: number;
    y0: number;
    x1: number;
    y1: number;
}
/** Slack around a frame's bounds when the bitmap is laid out, viewBox units: idle motion and gaze stay inside it. */
export declare const FIT_SLACK = 8;
/** Margin a frame keeps from the bitmap's edge for antialiasing, viewBox units. */
export declare const FIT_PAD = 1;
/**
 * The square to lay the bitmap out over: `prev` while it still holds `b`, else `prev` grown to
 * hold `b` with slack. Never larger than `cap` unless `b` itself leaves `cap`.
 */
export declare function fitSquare(prev: Square | null, b: Bounds, cap: Square): Square;
/** Whether this environment can paint avatars: a 2D canvas and Path2D (jsdom has neither). */
export declare function canvasSupported(): boolean;
/**
 * Each shape's matrix with the frame's root motion applied, and the bounds of everything the frame
 * paints, in viewBox units. Pure.
 */
export declare function framePlacement(frame: AvatarFrame): {
    matrices: Matrix[];
    bounds: Bounds;
};
/** Current material epoch, incremented on WebGL context restore so stills and cached bitmaps refresh. */
export declare function currentMaterialEpoch(): number;
/** Invalidate retained material bitmaps (e.g. after a WebGL2 context is restored). */
export declare function invalidateMaterialCache(): void;
/** Cancel any pending coat-stagger reservation when a surface pauses (e.g. offscreen or still). */
export declare function cancelDeferredCoat(surface: CanvasSurface): void;
/** Drop a surface from any pending stagger queue and release its GPU bitmap when unmounted. */
export declare function releaseCanvas(surface: CanvasSurface): void;
interface PaintedState {
    material: CanvasMaterial | null;
    epoch: number;
    fill: string;
    ink: string;
    layout: string;
    bodyScale: number;
    eyesKey: string;
    view: ViewBasis;
    rx: number;
    ry: number;
    rz: number;
}
export declare function eyesCacheKey(eyes: SurfaceEye[]): string;
/** A mounted canvas and the square and size its bitmap was last laid out at. */
export interface CanvasSurface {
    key: string;
    wrap: HTMLDivElement;
    canvas: HTMLCanvasElement;
    ctx: CanvasRenderingContext2D | null;
    /** The avatar's volume, for a fluffy coat: built when first asked for. Null at depth 0, which has no surface to coat. */
    volume: (() => Volume) | null;
    cap: Square;
    fit: Square | null;
    layout: string;
    left: number;
    top: number;
    transform: string;
    promoted: boolean;
    /** Last model-space bitmap painted on `canvas` when root motion is delegated to `wrap.style.transform`. */
    painted: PaintedState | null;
}
export declare function mountCanvas(el: HTMLElement, key: string, definition: AvatarDefinition, depth: number | undefined): CanvasSurface;
/**
 * Paint one frame `size` CSS pixels wide directly into `surface.canvas` (baking `frame.root` into
 * the bitmap so `toDataURL()` and still exports capture the full pose). A material falls back to
 * flat where it cannot be drawn.
 */
export declare function paintCanvas(surface: CanvasSurface, frame: AvatarFrame, size: number, fill?: string, ink?: string, material?: AvatarMaterial): void;
/**
 * Live-avatar entry point: checks the retained bitmap cache from `transform` before materializing
 * the full `AvatarFrame`. When no overlays are active and the 3D view/eyes/look are within
 * sub-pixel tolerance, only `wrap.style.transform` is updated. Returns the current eye key so the
 * caller can track blinks/morphs without recomputing it.
 */
export declare function paintLiveCanvas(surface: CanvasSurface, transform: LiveTransform, size: number, fill: string, ink: string, material?: AvatarMaterial, frameTime?: number): {
    eyesKey: string;
    reused: boolean;
    deferred: boolean;
};
export {};
//# sourceMappingURL=paint.d.ts.map