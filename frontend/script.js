const form = document.getElementById("search-form");
const input = document.getElementById("movie-input");
const button = document.getElementById("search-button");
const message = document.getElementById("message");
const results = document.getElementById("results");

form.addEventListener("submit", async function (event) {
    event.preventDefault(); // stops the page from reloading

    const movie = input.value.trim();

    results.innerHTML = "";

    if (movie === "") {
        message.textContent = "Please enter a movie name.";
        return;
    }

    message.textContent = "Loading...";
    button.disabled = true;

    try {
        const response = await fetch("/recommend?movie=" + encodeURIComponent(movie));
        const data = await response.json();

        if (!response.ok) {
            message.textContent = data.detail;
        } else {
            message.textContent = "Movies similar to " + data.match + ":";

            data.suggestions.forEach(function (title) {
                const item = document.createElement("li");
                item.textContent = title;
                results.appendChild(item);
            });
        }
    } catch (error) {
        message.textContent = "Could not get results. Check that the server is running.";
    }

    button.disabled = false;
});