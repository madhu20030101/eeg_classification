import os
import mne

# -------------------------------
# File paths
# -------------------------------
BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

DATA_DIR = os.path.join(BASE_DIR, "data", "sleep_edf")

PSG_FILE = os.path.join(DATA_DIR, "SC4001E0-PSG.edf")
HYPNOGRAM_FILE = os.path.join(DATA_DIR, "SC4001EC-Hypnogram.edf")

# -------------------------------
# Load PSG (Raw EEG)
# -------------------------------
print("Loading PSG file...")

raw = mne.io.read_raw_edf(
    PSG_FILE,
    preload=True
)

print("\nPSG Loaded Successfully!")

# -------------------------------
# Display information
# -------------------------------
print("\n==========================")
print("RAW INFORMATION")
print("==========================")
print(raw.info)

# -------------------------------
# Channel names
# -------------------------------
print("\nChannel Names:")
print(raw.ch_names)

# -------------------------------
# Sampling Frequency
# -------------------------------
print("\nSampling Frequency:")
print(raw.info["sfreq"], "Hz")

# -------------------------------
# Number of channels
# -------------------------------
print("\nNumber of Channels:")
print(len(raw.ch_names))

# -------------------------------
# Recording duration
# -------------------------------
duration = raw.times[-1]

print("\nRecording Duration:")
print(f"{duration:.2f} seconds")

# -------------------------------
# Load Sleep Stage Labels
# -------------------------------
print("\nLoading Hypnogram...")

annotations = mne.read_annotations(HYPNOGRAM_FILE)

print("Hypnogram Loaded Successfully!")

print("\nFirst 10 Sleep Stage Annotations:")
print(annotations[:10])

# -------------------------------
# Attach annotations
# -------------------------------
raw.set_annotations(annotations)

# -------------------------------
# Plot EEG
# -------------------------------
raw.plot(block=True)