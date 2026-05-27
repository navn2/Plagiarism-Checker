function toggleDarkMode() {
    document.body.classList.toggle("dark-mode");
}
function showLoading() {
    const bar = document.getElementById('loading-bar');
    bar.style.display = 'block';
    bar.style.width = '30%';
    setTimeout(() => bar.style.width = '100%', 100); // Simulate full load
}

function hideLoading() {
    const bar = document.getElementById('loading-bar');
    bar.style.width = '100%';
    setTimeout(() => {
        bar.style.display = 'none';
        bar.style.width = '0%';
    }, 300);
}
function showToast(message, type = "success") {
    const toast = document.createElement('div');
    toast.className = `toast show ${type}`;
    toast.textContent = message;

    document.body.appendChild(toast);

    setTimeout(() => {
        toast.classList.remove("show");
        toast.remove();
    }, 3000);
}
