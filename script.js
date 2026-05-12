function recommendMusic() {
    const emotion = document.getElementById("emotionInput").value.toLowerCase();
    const resultDiv = document.getElementById("result");

    let songs = "";

    if (emotion.includes("happy")) {
        songs = "😊 Happy Mood Songs:<br>• Happy – Pharrell Williams<br>• Can't Stop the Feeling – Justin Timberlake";
    } 
    else if (emotion.includes("sad")) {
        songs = "😢 Sad Mood Songs:<br>• Someone Like You – Adele<br>• Let Her Go – Passenger";
    } 
    else if (emotion.includes("angry")) {
        songs = "😠 Angry Mood Songs:<br>• Believer – Imagine Dragons<br>• Numb – Linkin Park";
    } 
    else if (emotion.includes("relaxed")) {
        songs = "😌 Relaxing Songs:<br>• Weightless – Marconi Union<br>• River – Leon Bridges";
    } 
    else {
        songs = "🎵 I couldn’t detect the mood. Try words like happy, sad, angry, relaxed.";
    }

    resultDiv.innerHTML = songs;
}