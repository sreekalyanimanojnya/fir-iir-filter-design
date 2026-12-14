"""Design FIR and IIR low-pass filters and compare how well they clean a noisy signal."""
import numpy as np, matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from scipy import signal

fs = 1000
t = np.arange(0, 2, 1 / fs)
rng = np.random.default_rng(0)
clean = np.sin(2 * np.pi * 5 * t) + 0.5 * np.sin(2 * np.pi * 12 * t)
noisy = clean + 0.8 * np.sin(2 * np.pi * 50 * t) + 0.3 * rng.normal(size=t.size)  # 50 Hz mains hum + noise

fc = 25  # cutoff (Hz)
b_iir, a_iir = signal.butter(6, fc, fs=fs)      # 6th-order Butterworth (IIR)
b_fir = signal.firwin(101, fc, fs=fs)           # 101-tap windowed-sinc (FIR)
iir = signal.filtfilt(b_iir, a_iir, noisy)      # zero-phase filtering so outputs align with the input
fir = signal.filtfilt(b_fir, [1.0], noisy)

snr = lambda x: 10 * np.log10(np.sum(clean ** 2) / np.sum((x - clean) ** 2))
print(f"SNR noisy: {snr(noisy):.1f} dB | IIR: {snr(iir):.1f} dB | FIR: {snr(fir):.1f} dB")
for name, (b, a) in {"IIR (Butterworth)": (b_iir, a_iir), "FIR (101 taps)": (b_fir, [1.0])}.items():
    w, h = signal.freqz(b, a, worN=[50], fs=fs)
    print(f"{name}: attenuation at 50 Hz = {-20 * np.log10(abs(h[0])):.1f} dB")

fig, ax = plt.subplots(1, 2, figsize=(11, 3.8))
for (b, a), lab in (((b_iir, a_iir), "IIR Butterworth (order 6)"), ((b_fir, [1.0]), "FIR (101 taps)")):
    w, h = signal.freqz(b, a, fs=fs)
    ax[0].plot(w, 20 * np.log10(abs(h) + 1e-12), label=lab)
ax[0].set(xlim=(0, 150), ylim=(-100, 5), xlabel="Frequency (Hz)", ylabel="Magnitude (dB)", title="Frequency response")
ax[0].axvline(fc, ls="--", color="gray"); ax[0].legend(); ax[0].grid(alpha=.3)
s = slice(0, 500)
ax[1].plot(t[s], noisy[s], color="#bbb", label="noisy"); ax[1].plot(t[s], clean[s], "k--", label="clean")
ax[1].plot(t[s], iir[s], label="IIR output"); ax[1].plot(t[s], fir[s], label="FIR output", alpha=.8)
ax[1].set(xlabel="Time (s)", title="Filtering a noisy signal"); ax[1].legend(fontsize=8)
plt.tight_layout(); plt.savefig("results.png", dpi=120)
