const form = document.getElementById("appointmentForm");
const status = document.getElementById("status");
const ring = document.getElementById("ring");
const toast = document.getElementById("toast");

form.addEventListener("submit", function (e) {
    e.preventDefault();

    const name = nameInput();
    const purpose = purposeInput();

    status.innerText = "📲 Incoming Call...";
    ring.play();

    setTimeout(() => {
        ring.pause();
        ring.currentTime = 0;
        startConversation(name, purpose);
    }, 3000);
});

function startConversation(name, purpose) {
    speak(`Hello ${name}. This is your AI appointment agent.`);
    
    setTimeout(() => {
        speak(`I am calling to confirm your appointment for ${purpose}.`);
    }, 3000);

    setTimeout(() => {
        speak(`Your appointment is successfully booked. Thank you.`);
        status.innerText = "✅ Appointment Completed";
        showNotification();
    }, 7000);
}

function speak(text) {
    const msg = new SpeechSynthesisUtterance(text);
    msg.lang = "en-US";
    window.speechSynthesis.speak(msg);
}

function showNotification() {
    toast.innerText = "📩 SMS & WhatsApp Sent Successfully!";
    toast.classList.add("show");

    setTimeout(() => {
        toast.classList.remove("show");
    }, 4000);
}

function nameInput() {
    return document.getElementById("name").value;
}

function purposeInput() {
    return document.getElementById("purpose").value;
}
