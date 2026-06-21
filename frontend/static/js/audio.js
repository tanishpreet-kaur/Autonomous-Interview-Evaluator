let mediaRecorder = null;
let audioChunks = [];
let audioContext = null;
let analyser = null;
let meterAnimation = null;
let stream = null;
let isRecording = false;

async function startRecording() {
    stream = await navigator.mediaDevices.getUserMedia({
        audio: {
            echoCancellation: true,
            noiseSuppression: true,
            autoGainControl: true
        }
    });

    mediaRecorder = new MediaRecorder(stream, {
        mimeType: "audio/webm;codecs=opus"
    });

    audioChunks = [];

    mediaRecorder.onstart = () => {
        isRecording = true;
        console.log("🎤 Recording started");
    };

    mediaRecorder.ondataavailable = (e) => {
        console.log("🎧 Chunk size:", e.data.size);
        if (e.data.size > 0) {
            audioChunks.push(e.data);
        }
    };

    mediaRecorder.start(500); 
    
    audioContext = new AudioContext();
    await audioContext.resume();

    const source = audioContext.createMediaStreamSource(stream);

    analyser = audioContext.createAnalyser();
    analyser.fftSize = 256;

    source.connect(analyser);

    const dataArray = new Uint8Array(analyser.frequencyBinCount);
    const meter = document.getElementById("audio-level");

    function updateMeter() {
        if (!meter) return;

        analyser.getByteFrequencyData(dataArray);

        let sum = 0;
        for (let i = 0; i < dataArray.length; i++) {
            sum += dataArray[i];
        }

        const volume = sum / dataArray.length;
        meter.style.width = Math.min(volume, 100) + "%";

        meterAnimation = requestAnimationFrame(updateMeter);
    }

    updateMeter();
}

async function stopAndUploadAudio() {
    return new Promise((resolve) => {
        if (!mediaRecorder || mediaRecorder.state !== "recording") {
            console.warn("Recorder not active");
            resolve("");
            return;
        }

        mediaRecorder.onstop = async () => {
            isRecording = false;
            cancelAnimationFrame(meterAnimation);

            if (audioContext) audioContext.close();
            if (stream) stream.getTracks().forEach(t => t.stop());

            console.log("🎧 Total chunks:", audioChunks.length);

            if (audioChunks.length === 0) {
                console.warn("No audio chunks captured");
                resolve("");
                return;
            }

            const audioBlob = new Blob(audioChunks, { type: "audio/webm" });
            console.log("🎧 Blob size:", audioBlob.size);

            audioChunks = [];

            const formData = new FormData();
            formData.append("audio", audioBlob, "answer.webm");

            try {
                const res = await fetch("/audio/upload", {
                    method: "POST",
                    body: formData
                });

                const data = await res.json();
                resolve(data.transcript || "");
            } catch (err) {
                console.error("Upload failed:", err);
                resolve("");
            }
        };

        mediaRecorder.stop();
    });
}
