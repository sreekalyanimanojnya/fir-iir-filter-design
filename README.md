# 01 FIR vs IIR filter design (Beginner, DSP)

A 5 Hz + 12 Hz signal is corrupted by 50 Hz mains hum and random noise. I design a 6th-order Butterworth (IIR) and a 101-tap windowed-sinc (FIR) low-pass filter at 25 Hz and compare them.

![results](results.png)

| | SNR | Attenuation at 50 Hz |
|---|---|---|
| Noisy input | 1.8 dB | n/a |
| IIR (Butterworth) | 21.4 dB | 36.4 dB |
| FIR (101 taps) | 22.6 dB | 58.2 dB |

**What I learned:** IIR filters reach a sharp cutoff with far fewer coefficients (7 vs 101), but FIR filters can have exactly linear phase and are always stable. Zero-phase filtering (`filtfilt`) was used so both outputs line up with the input. In real-time use it isn't possible, and a causal IIR filter would add phase distortion.

Run: `python main.py`

## Install
```bash
pip install -r requirements.txt
```

## Author
Sree Kalyani Manojnya, ECE with Data Science, SRM. See also [HeartGuard Edge](https://github.com/sreekalyanimanojnya/Heartguard-edge) and [modulation-classifier](https://github.com/sreekalyanimanojnya/modulation-classifier).
