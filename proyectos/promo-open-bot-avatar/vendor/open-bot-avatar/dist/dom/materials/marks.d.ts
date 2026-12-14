import { type FramePath } from '../../render.ts';
import { type Volume } from '../../volume.ts';
import type { CanvasMaterial } from './material.ts';
/**
 * An outline as a model: a volume in the 100-unit box an avatar's body is built in, the outline's
 * box centred on CENTRE, `scale` model units to one of the outline's own.
 */
interface OutlineModel {
    key: string;
    volume: Volume;
    scale: number;
    cx: number;
    cy: number;
}
/**
 * The model of an outline, or null for one no volume can be built from. Its stroke is made as
 * wide as a capsule's model (twice RADIUS), so the pile reads on it as it does on the built-in
 * marks: the width of the stroke is taken as twice the outline's filled area over the length of
 * its contours.
 */
export declare function outlineModel(d: string, box: FramePath['box']): OutlineModel | null;
/**
 * Paint one part of a mark in a material, under the context's transform (which animates it).
 * `scale` is device pixels per viewBox unit. False where the material can't draw it (it returned
 * no image, or the outline can't be built into a volume): the caller fills the part's path.
 */
export declare function paintMark(material: CanvasMaterial, ctx: CanvasRenderingContext2D, part: {
    d: string;
    box: FramePath['box'];
    round: boolean;
}, scale: number, color: string): boolean;
export {};
//# sourceMappingURL=marks.d.ts.map