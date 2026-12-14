// Frame format for the whole engine. ?vertical=1 → 1080×1920 (9:16, phones); otherwise 1920×1080 (16:9).
export const VERTICAL = new URLSearchParams(globalThis.location?.search ?? '').has('vertical');
export const W = VERTICAL ? 1080 : 1920, H = VERTICAL ? 1920 : 1080;
