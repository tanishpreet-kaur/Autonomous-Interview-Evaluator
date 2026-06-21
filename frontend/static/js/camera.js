const video = document.getElementById("video");
const canvas = document.createElement("canvas");

async function startCamera() {
    const stream = await navigator.mediaDevices.getUserMedia({ video: true });
    video.srcObject = stream;
}

async function analyzeVideo() {
    canvas.width = video.videoWidth;
    canvas.height = video.videoHeight;
    canvas.getContext("2d").drawImage(video, 0, 0);

    const blob = await new Promise(resolve =>
        canvas.toBlob(resolve, "image/jpeg")
    );

    const formData = new FormData();
    formData.append("frame", blob);

    const res = await fetch("/video/analyze", {
        method: "POST",
        body: formData
    });

    return await res.json();
}

startCamera();
