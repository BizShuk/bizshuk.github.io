---
topic: 8.multimodal-speech-and-voice-ai
question_count: 25
source_commit: 14c0106e2794bd4d355e6a9145b375a19b912bac
source_synced_at: 2026-09-20
---

# Multimodal, Speech and Voice AI

| Question | Asked at |
| --- | --- |
| [Budget the latency for a real-time voice agent: VAD, ASR, LLM, TTS, network. Where does the time go?](budget-latency-real-time-voice-agent-bdf1af.md) | sarvam, elevenlabs |
| [How do you handle code-switching and accents in a production ASR system?](handle-code-switching-accents-production-asr-87e2e3.md) | sarvam, abridge |
| [How do vision-language models get images into an LLM: projector, cross-attention, or native tokens?](vision-language-models-get-images-into-63b5fe.md) | meta, alibaba-qwen |
| [Explain action chunking. Why predict a sequence of future actions instead of the next one?](action-chunking-predict-sequence-future-actions-7decac.md) | figure-ai |
| [Design barge-in / interruption handling for a voice agent.](barge-interruption-handling-voice-agent-381bde.md) | elevenlabs |
| [Budget the end-to-end latency for a real-time voice agent. Why is time-to-first-audio a different problem from an LLM's time-to-first-token?](budget-end-end-latency-real-time-285061.md) | elevenlabs |
| [Bulbul-style TTS has to speak code-mixed, mixed-script text naturally. What are the hard parts of text normalization and prosody for Indian-language TTS?](bulbul-style-tts-has-speak-code-ec391c.md) | sarvam |
| [Why carry lidar, radar and cameras rather than cameras alone? Where would you fuse them?](carry-lidar-radar-cameras-rather-than-aa6d61.md) | waymo |
| [Cascaded ASR+LLM+TTS versus native speech-to-speech: argue both sides.](cascaded-asr-llm-tts-versus-native-32c447.md) | elevenlabs |
| [What changes when you move from images to video?](changes-move-from-images-video-107f2c.md) | meta |
| [Your chat agent is moving to the phone. What actually changes?](chat-agent-moving-phone-actually-changes-27eaeb.md) | sierra |
| [Design a diarisation system and explain how you attribute roles, not just clusters.](diarisation-system-attribute-roles-not-just-ecdc86.md) | abridge |
| [Design the dubbing pipeline: an English video becomes Spanish, same speakers, same timing.](dubbing-pipeline-english-video-becomes-spanish-a215e8.md) | elevenlabs |
| [How do you evaluate ASR quality beyond WER, and TTS quality when there is no single correct output?](evaluate-asr-quality-beyond-wer-tts-280ef3.md) | elevenlabs |
| [How would you fuse camera, radar and IMU inputs into a single perception stack, and where would you fuse them?](fuse-camera-radar-imu-inputs-into-4c5413.md) | tesla |
| [Helix splits into a large slow model and a small fast one. Why not run a single end-to-end network?](helix-splits-into-large-slow-model-372cc0.md) | figure-ai |
| [How do modern multimodal models get image and video understanding into an LLM, and what changes for video specifically?](modern-multimodal-models-get-image-video-3bc4f1.md) | meta |
| [Our audio is a clinic room: two or three speakers, background noise, accents, and a vocabulary full of drug names. How would you build and improve the ASR for that?](our-audio-clinic-room-two-three-5ba710.md) | abridge |
| [Qwen2.5-VL uses a native dynamic-resolution ViT with window attention and multimodal RoPE. Why native resolution instead of fixed tiling, and what does MRoPE encode?](qwen2-vl-uses-native-dynamic-resolution-81bc73.md) | alibaba-qwen |
| [Explain streaming TTS chunking and jitter-buffer sizing.](streaming-tts-chunking-jitter-buffer-sizing-a9899a.md) | elevenlabs |
| [Text normalisation is where TTS quality actually dies in production. Walk me through it.](text-normalisation-where-tts-quality-actually-91d352.md) | elevenlabs |
| [What is a vision-language-action model, and how is it different from an LLM with tools?](vision-language-action-model-different-from-6f594d.md) | figure-ai |
| [Build a Voice Activity Detector from scratch. How do you make it robust for phone-quality Indian-language audio?](voice-activity-detector-from-scratch-make-bec898.md) | sarvam |
| [Whisper transcribes Hinglish poorly, often forcing output into one language or hallucinating. Why, and how would you build an ASR that handles code-mixed speech?](whisper-transcribes-hinglish-poorly-often-forcing-901818.md) | sarvam |
| [How would you build multimodal retrieval over images, video and text in one index?](multimodal-retrieval-over-images-video-text-f76a38.md) | — |
