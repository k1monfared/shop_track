// Background service worker for receipt scanner extension

chrome.runtime.onInstalled.addListener(() => {
    console.log('[Receipt Scanner] Extension installed');

    // Set default settings
    chrome.storage.sync.get(['ocrServer'], (result) => {
        if (!result.ocrServer) {
            chrome.storage.sync.set({
                ocrServer: 'http://localhost:8000'
            });
        }
    });
});

// Listen for messages from content scripts
chrome.runtime.onMessage.addListener((request, sender, sendResponse) => {
    if (request.action === 'processReceipt') {
        processReceipt(request.file, request.settings)
            .then(result => sendResponse({success: true, data: result}))
            .catch(error => sendResponse({success: false, error: error.message}));

        return true;  // Keep channel open for async response
    }
});

async function processReceipt(file, settings) {
    // This could handle receipt processing in the background
    // For now, it's handled in the content script
    return {status: 'ok'};
}
