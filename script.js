const API_BASE = "https://3kn8kivfga.execute-api.us-east-1.amazonaws.com";

async function createNote() {
    const titleInput = document.getElementById("title");
    const contentInput = document.getElementById("content");

    const title = titleInput.value.trim();
    const content = contentInput.value.trim();

    if (!title && !content) {
        alert("Please enter a title or content");
        return;
    }

    const response = await fetch(`${API_BASE}/notes`, {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify({ title, content })
    });

    const data = await response.json();

    alert("Note Created: " + data.id);

    // Clear inputs
    titleInput.value = "";
    contentInput.value = "";

    // Refresh notes list
    getNotes();
}

async function getNotes() {
    const response = await fetch(`${API_BASE}/notes`);
    const notes = await response.json();

    let html = "";

    notes.forEach(n => {
        html += `
            <div class="border p-3 mb-3 rounded bg-gray-50">
                <h3 class="font-bold">${n.title}</h3>
                <p>${n.content}</p>
                <small class="text-gray-600">${n.created_at}</small><br>

                <button 
                    onclick="deleteNote('${n.id}')"
                    class="bg-red-600 text-white px-3 py-1 mt-2 rounded">
                    Delete
                </button>
            </div>
        `;
    });

    document.getElementById("notes").innerHTML = html;
}

async function deleteNote(id) {
    const response = await fetch(`${API_BASE}/notes/${id}`, {
        method: "DELETE"
    });

    const data = await response.json();
    alert(data.message);

    // Reload notes
    getNotes();
}
