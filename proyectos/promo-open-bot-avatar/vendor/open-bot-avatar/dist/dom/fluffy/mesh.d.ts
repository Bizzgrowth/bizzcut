import { type MaterialShape } from '../materials/shape.ts';
export interface FluffyMesh {
    /** Position and outward normal per vertex (6 floats). */
    vertices: Float32Array;
    /** The triangles twice: as the grid gives them, then with those around the eyes refined. */
    indices: Uint32Array;
    /**
     * Where each set sits in `indices`. A small avatar is drawn from the coarse one, and so are the
     * shells at any size. Every triangle winds the same way seen from outside.
     */
    coarse: IndexRange;
    fine: IndexRange;
    /**
     * Hair roots, independent of the triangles: position, normal and two random numbers (8 floats).
     * Stored in ROOT_PASSES passes over the surface, so the first few passes are an even share of
     * the coat (see rootsIn).
     */
    roots: Float32Array;
}
export interface IndexRange {
    start: number;
    count: number;
}
export type { Capsule } from '../materials/shape.ts';
export type FluffyShape = MaterialShape;
/** Grid spacing, viewBox units. */
export declare const STEP = 1.05;
/**
 * The roots are stored in this many passes over the surface, each taking every ROOT_PASSES-th
 * root. Each pass runs along the surface, which draws faster than roots in random order.
 */
export declare const ROOT_PASSES = 8;
/** How many of `total` roots the first `passes` passes hold. */
export declare function rootsIn(total: number, passes: number): number;
export interface MeshOptions {
    /** Merge the mesh down to cells this wide, viewBox units (see mergeMesh). The grid's own step, the default, keeps every triangle. */
    cell?: number;
    /** Refine the triangles around the eyes. Without, `fine` is `coarse`: for a mesh only drawn too small to show a socket's profile. */
    sockets?: boolean;
    /** Scatter the hair roots. Without, there are none: for a second mesh of a shape whose roots are already kept. */
    roots?: boolean;
}
export declare function buildMesh(shape: FluffyShape, options?: MeshOptions): FluffyMesh;
//# sourceMappingURL=mesh.d.ts.map