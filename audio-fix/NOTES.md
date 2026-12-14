# 校园阳光 — fixing the mispronounced 园 (yuán)

Output: `校园阳光_fixed_final.mp3` (same length as the original, 116.6755 s; original `校园阳光_full.mp3` untouched).

## Method
1. **Donor**: 远 at 101.0–101.8 s, same singer. It is a D+A chord. `mask.py` isolates the D voice with an
   STFT comb mask (harmonics of 292 Hz, 4096 window); the A voice drops ~94 dB -> `donor_masked.wav`.
2. **Voice**: unvoiced "yu" glide (101.02–101.27) compressed into 10.13–10.27 s; clean steady vowel
   (101.27–101.55) stretched and ping-pong looped to 11.645 s; all pitch-shifted +2.04 st (D4 -> E4, 329.6 Hz)
   with `rubberband -3 -F`. Voice level = 0.8 x region RMS. (`build14.py`, `cfg10.py`)
3. **Backing** (the old vocal is removed, the band kept): STFT L/R panning mask keeps off-centre content in
   its own L/R channel (ratio |L-R|/(|L|+|R|) ramped 0.25–0.6), x1.6, plus <260 Hz bass per channel.
   (A +/-side build sounded one-channel; the panning mask fixed it.)
4. **Blend (v14b)**: mask floor 0.15 keeps a little centre content for body; above 3–6 kHz the original is kept
   entirely (the patch was 10–15 dB duller than its neighbours there); mask smoothed over time/frequency;
   80 ms edge crossfades. Check with `spec.py` (band levels vs surrounding bars).
5. **Second 园**: `find.py` matched the first phrase against the whole song (log-spectrogram correlation 0.97
   at +51.59 s; next best 0.57). `refine.py` -> sample-level shift 51.600 s, waveform correlation 0.9989.
   `paste2.py` copies the finished patch over 61.73–63.245 s with 80 ms crossfades.

Run: `python mask.py` (donor), `venv/bin/python build14.py cfg14b.py n`, `python paste2.py`, then ffmpeg -> mp3.
Scripts read `orig.wav`/`donor_masked.wav` from the working directory (paths are scratch-relative).
