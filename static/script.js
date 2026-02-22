function deleteEstimate(id) {
    fetch("/delete", {
        method: "POST",
        headers: {
            "Content-Type": "application/x-www-form-urlencoded"
        },
        body: `id=${id}`
    })
    .then(response => response.json())
    .then(data => {
        if (data.success) {
            document.getElementById(`row-${id}`).remove();
        }
    })
    .catch(error => {
        console.error("Error:", error);
    });
}
