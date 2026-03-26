async function uploadPDF() {
    let file = document.getElementById("pdfFile").files[0];
    let formData = new FormData();
    formData.append("file", file);

    await fetch("/upload", {
        method: "POST",
        body: formData
    });

    alert("PDF Uploaded!");
}

async function ask() {
    let query = document.getElementById("query").value;

    let formData = new FormData();
    formData.append("query", query);

    let res = await fetch("/ask", {
        method: "POST",
        body: formData
    });

    let data = await res.json();

    let chatbox = document.getElementById("chatbox");
    chatbox.innerHTML += `<p><b>You:</b> ${query}</p>`;
    chatbox.innerHTML += `<p><b>Bot:</b> ${data.answer}</p>`;
}