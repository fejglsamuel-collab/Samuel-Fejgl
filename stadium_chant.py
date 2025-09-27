from pydub import AudioSegment
from pydub.generators import Sine

# Settings for chant and pauses
duration_ms = 800      # Duration of each "call"
pause_ms = 400         # Pause between calls
final_shout_duration = 1200  # Duration of the final shout

# Generate the basic chant tone and pauses
tone = Sine(130).to_audio_segment(duration=duration_ms).apply_gain(-3)
pause = AudioSegment.silent(duration=pause_ms)
final_shout = Sine(180).to_audio_segment(duration=final_shout_duration).apply_gain(0)

# Build the "stadium chant"
# 4x (tone + pause): "Samuel Fejgl!"
chant = (tone + pause) * 4
# 3x (tone + pause): "Fejgl! Fejgl! Fejgl!"
chant += (tone + pause) * 3
chant += pause  # Final pause before the shout
# Final shout: "SamuelFejgl!"
chant += final_shout

# Export the chant as an MP3 file
chant.export("samuel_fejgl_stadionovy_choral.mp3", format="mp3")
