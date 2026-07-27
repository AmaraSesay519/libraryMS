const API_URL = "/books"; // We use a relative path since HTML and API are on the same server

// Load all books when the page opens
document.addEventListener("DOMContentLoaded", loadBooks);

// Handle the "Add Book" form
document.getElementById("bookForm").addEventListener("submit", async function (e) {
    e.preventDefault(); // stops the page from refreshing

    const title = document.getElementById("title").value;
    const author = document.getElementById("author").value;
    const year = document.getElementById("year").value;

    await fetch(API_URL, {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify({
            title: title,
            author: author,
            year_published: year ? parseInt(year) : null
        })
    });

    document.getElementById("bookForm").reset(); // clear the form
    loadBooks(); // refresh the table
});

// Get all books and show them in the table
async function loadBooks() {
    const response = await fetch(API_URL);
    const books = await response.json();

    const tbody = document.getElementById("booksBody");
    tbody.innerHTML = ""; // clear old rows

    books.forEach(book => {
        const row = document.createElement("tr");
        row.innerHTML = `
            <td>${book.title}</td>
            <td>${book.author}</td>
            <td>${book.year_published ?? ""}</td>
            <td>${book.available ? "Yes" : "No"}</td>
            <td>
                <button class="edit-btn" onclick="toggleAvailable(${book.id}, ${book.available})">Toggle Available</button>
                <button class="delete-btn" onclick="deleteBook(${book.id})">Delete</button>
            </td>
        `;
        tbody.appendChild(row);
    });
}

// Update a book's availability
async function toggleAvailable(id, currentStatus) {
    await fetch(`${API_URL}/${id}`, {
        method: "PUT",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify({ available: !currentStatus })
    });
    loadBooks();
}

// Delete a book
async function deleteBook(id) {
    await fetch(`${API_URL}/${id}`, { method: "DELETE" });
    loadBooks();
}