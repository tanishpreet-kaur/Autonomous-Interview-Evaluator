let askedIds = [];
let currentQuestionId = null;
let currentQuestionText = "";
let lastScore = 0;

document.addEventListener("DOMContentLoaded", () => {
    const questionEl = document.getElementById("question");
    const nextBtn = document.getElementById("nextBtn");
    const startBtn = document.getElementById("startBtn");
    const stopBtn = document.getElementById("stopBtn");
    const feedbackEl = document.getElementById("feedback");
    const scoreEl = document.getElementById("score");
    const resultBox = document.getElementById("resultBox");

    stopBtn.disabled = true;

    fetchNextQuestion();
 
    startBtn.addEventListener("click", async () => {
        try {
            await startRecording();
            startBtn.disabled = true;
            stopBtn.disabled = false;
        } catch {
            alert("Microphone access denied.");
        }
    });

    stopBtn.addEventListener("click", async () => {
        stopBtn.disabled = true;

        const transcript = await stopAndUploadAudio();

        if (!transcript || transcript.trim().length < 3) {
            alert("No audio detected.");
            startBtn.disabled = false;
            return;
        }

        await evaluateAnswer(transcript); 
        startBtn.disabled = false;
    });

    nextBtn.addEventListener("click", fetchNextQuestion);

    async function fetchNextQuestion() {
        const res = await fetch("/interview/next", {
            method: "POST",
            headers: { "Content-Type": "application/json" },
            body: JSON.stringify({
                previous_score: lastScore,
                asked_ids: askedIds
            })
        });

        const data = await res.json();

        if (data.message === "Interview completed") {
            questionEl.innerText = "Interview completed!";
            nextBtn.disabled = true;
            return;
        }

        currentQuestionId = data.question_id;
        askedIds = data.asked_ids || [];
        questionEl.innerText = data.question;
        currentQuestionText = data.question;


        if (resultBox) resultBox.style.display = "none";
    }

    async function evaluateAnswer(transcript) {
        let visionScores = {};
        if (typeof analyzeVideo === "function") {
            visionScores = await analyzeVideo();
        }

        const res = await fetch("/feedback/evaluate", {
            method: "POST",
            headers: { "Content-Type": "application/json" },
            body: JSON.stringify({
                body: JSON.stringify({
                    question: currentQuestionText,
                    transcript: transcript,
                    vision_scores: visionScores
            })

            })
        });

        const data = await res.json();
        lastScore = data.final_score ?? 0;

        scoreEl.innerText = `Confidence Score: ${(lastScore * 100).toFixed(1)}%`;
        feedbackEl.innerText = "Answer evaluated successfully.";
        resultBox.style.display = "block";
    }
});
