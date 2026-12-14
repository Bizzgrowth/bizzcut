/** The values of the `pass` uniform. */
export declare const PASS: {
    readonly body: 0;
    readonly shell: 1;
    readonly strand: 2;
};
export declare const vertexShader: string;
/**
 * `fewerReads` is for an avatar drawn small: the pile is then finer than a pixel, the volume is read
 * from its smaller levels, and two neighboring reads of the brush can be one read between them.
 */
export declare const fragmentShader: (fewerReads: boolean) => string;
//# sourceMappingURL=shaders.d.ts.map