# Spatial Audio ("8D")

Offer "8D" honestly as **binaural spatial audio for headphones**.
- Prototype offline: `python scripts/spatialize.py project.json mix.wav` (ITD/ILD/head-shadow approx; strong L/R, weak front/back & height).
- Interactive web: Web Audio `PannerNode({ panningModel: "HRTF", distanceModel: "inverse" })`. Start after user tap, include bypass, sync `AudioListener` to camera, include vertical orbit motion (`positionY`).
- High-end offline: SOFA measured HRTF (`ffmpeg sofalizer` w/ `libmysofa`). Distribution: **IAMF 2.0.0** (Eclipsa Audio) or Ambisonics.
- Mix: centre voice/bass, move effects, ~-14 LUFS web, true peak < -1 dBTP, verify headphones + speakers + mono correlation (`qa_suite.py`).


## Spatial audio engineering detail
### Terminology
- **Stereo panning:** distributes a signal between left/right channels; it does not encode full 3D localisation.
- **Binaural/HRTF:** filters sound using head-related transfer functions, typically producing headphone spatial cues. Results vary by listener anatomy and HRTF dataset.
- **Ambisonics:** scene-based soundfield representation; decode for a target playback layout.
- **Object-based audio:** stores audio objects plus metadata for renderer-dependent placement.

### Web Audio implementation
Use one `AudioContext` and a single listener. Position sources and listener in the same coordinate system as the scene. Use `PannerNode` with `panningModel='HRTF'` where supported, choose distance model deliberately, and update positions from scene transforms. Resume the AudioContext after a user gesture. Include mute, bypass and a conventional stereo fallback. Avoid abrupt parameter jumps; schedule AudioParam ramps.

### Offline prototype limits
The bundled `spatialize.py` uses simplified interaural delay/level and filtering approximations. It does not implement measured HRTFs, elevation-dependent pinna cues, room acoustics or personalised transfer functions. Label output `stereo spatialisation prototype` rather than certified binaural/8D audio.

### Loudness and delivery
Specify target platform and delivery spec before normalising. Measure integrated loudness and true peak with a standards-aware meter; sample peak is not true peak. Dialogue intelligibility takes priority. Check mono compatibility, polarity, clipping, codec conversion and loudness after final encoding.
