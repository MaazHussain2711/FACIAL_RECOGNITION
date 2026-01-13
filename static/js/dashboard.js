/* ============================================================
   DASHBOARD.JS
   Handles live updates from backend + button actions
   ============================================================ */

// Refresh tracking status from backend every 300 ms
setInterval(() => {
    fetch("/status")
        .then(response => response.json())
        .then(data => {
            document.getElementById("name").innerText = data.name;
            document.getElementById("position").innerText = data.position;
            document.getElementById("distance").innerText = data.distance;
            document.getElementById("confidence").innerText = data.confidence;
            document.getElementById("identity").innerText = data.identity;

            let followStatus = document.getElementById("follow");

            if (data.follow === "ON") {
                followStatus.innerText = "ON";
                followStatus.classList.remove("follow-off");
                followStatus.classList.add("follow-on");
            } else {
                followStatus.innerText = "OFF";
                followStatus.classList.remove("follow-on");
                followStatus.classList.add("follow-off");
            }
        })
        .catch(err => console.error("Status update error:", err));
}, 300);


// Toggle follow mode
function toggleFollow() {
    fetch("/toggle_follow")
        .then(() => {
            console.log("Follow mode toggled");
        })
        .catch(err => console.error("Toggle error:", err));
}


// Exit dashboard → go back to homepage
function exitDashboard() {
    window.location.href = "/";
}
