# Shader & Procedural Math Cookbook

This is a tested-pattern reference, not a promise that every snippet is drop-in for every renderer version. Record package version and validate shader nodes in the target renderer.

## Deterministic PRNG (mulberry32)
```js
export const mulberry32 = (seed) => {
  let s = seed >>> 0;
  return () => {
    s = (s + 0x6D2B79F5) >>> 0;
    let t = s;
    t = Math.imul(t ^ (t >>> 15), t | 1);
    t ^= t + Math.imul(t ^ (t >>> 7), t | 61);
    return ((t ^ (t >>> 14)) >>> 0) / 4294967296;
  };
};
```

## Pure time functions
```js
export const clamp01 = x => Math.max(0, Math.min(1, x));
export const smoothstep01 = x => {
  const u = clamp01(x);
  return u * u * (3 - 2 * u);
};
export const easeInOutCubic = x => {
  const u = clamp01(x);
  return u < 0.5 ? 4*u*u*u : 1 - Math.pow(-2*u + 2, 3)/2;
};
export const segmentTime = (t, start, end) =>
  end <= start ? 1 : clamp01((t - start) / (end - start));
export const springAt = (t, frequency = 6, damping = 0.72) => {
  if (t <= 0) return 0;
  const z = Math.max(0.001, Math.min(0.999, damping));
  const w = frequency * Math.sqrt(1 - z*z);
  return 1 - Math.exp(-z*frequency*t) *
    (Math.cos(w*t) + (z*frequency/w)*Math.sin(w*t));
};
```

## Wetness masks (conceptual shader equations)
`wet = smoothstep(thresholdLow, thresholdHigh, mask)`
`albedo = mix(dryAlbedo, wetAlbedo, wet)`
`roughness = mix(dryRoughness, wetRoughness, wet)`
`normal = normalize(mix(dryNormal, wetNormal, wet))`
Use a measured or art-directed mask; avoid a global uniform wetness slider. Preserve dry islands, pooling and gravity direction.

## Stylised outline
Inverted hull: duplicate the mesh, use smoothed normals, expand by a scale-relative amount, render backfaces with an unlit ink material. Inspect intersections at joints and silhouette corners. Screen-space outlines are an alternative when consistent pixel width is required.

## Film grain
Generate grain in a declared colour space and scale it by luminance if the desired look calls for it. Keep grain stable or temporally coherent; independent per-frame noise can shimmer. Test at delivery resolution and compression quality.

## Shader review checklist
- correct colour space and texture role
- bounded parameters and no NaN/Inf
- stable UV/object/world coordinates
- correct tangent basis and normal-map convention
- consistent roughness scale
- no temporal shimmer or camera-dependent artefacts
- fallback for unsupported node/material features
