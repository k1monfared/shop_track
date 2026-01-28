// Load saved settings
chrome.storage.sync.get(['ocrServer', 'accountId'], (result) => {
    if (result.ocrServer) {
        document.getElementById('ocrServer').value = result.ocrServer;
    } else {
        document.getElementById('ocrServer').value = 'http://localhost:8000';
    }

    if (result.accountId) {
        document.getElementById('accountId').value = result.accountId;
    }
});

// Save settings
document.getElementById('saveSettings').addEventListener('click', () => {
    const ocrServer = document.getElementById('ocrServer').value;
    const accountId = document.getElementById('accountId').value;

    chrome.storage.sync.set({
        ocrServer: ocrServer,
        accountId: accountId
    }, () => {
        showStatus('Settings saved successfully!', 'success');
    });
});

function showStatus(message, type) {
    const statusEl = document.getElementById('status');
    statusEl.textContent = message;
    statusEl.className = `status ${type}`;

    setTimeout(() => {
        statusEl.className = 'status';
    }, 3000);
}
