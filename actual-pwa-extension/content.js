// Inject receipt scanner button into Actual Budget UI
(function() {
    'use strict';

    // Wait for page to load
    if (document.readyState === 'loading') {
        document.addEventListener('DOMContentLoaded', init);
    } else {
        init();
    }

    function init() {
        console.log('[Receipt Scanner] Initializing extension...');

        // Find a good place to inject the button
        // This is a placeholder - actual integration point depends on Actual Budget's UI structure
        injectReceiptButton();

        // Monitor for page navigation in SPA
        observePageChanges();
    }

    function injectReceiptButton() {
        // Create scan button
        const scanButton = document.createElement('button');
        scanButton.id = 'receipt-scan-button';
        scanButton.className = 'receipt-scan-btn';
        scanButton.innerHTML = '📷 Scan Receipt';
        scanButton.title = 'Upload and process a receipt';

        scanButton.addEventListener('click', openReceiptUpload);

        // Try to find the account view or transaction list
        // This is a generic approach - may need adjustment based on Actual Budget's structure
        const targetContainer = document.querySelector('[data-testid="transactions-table"]') ||
                               document.querySelector('.transactions-list') ||
                               document.querySelector('main') ||
                               document.body;

        if (targetContainer && !document.getElementById('receipt-scan-button')) {
            // Create a container for our button
            const buttonContainer = document.createElement('div');
            buttonContainer.id = 'receipt-scanner-container';
            buttonContainer.style.cssText = 'position: fixed; bottom: 20px; right: 20px; z-index: 9999;';
            buttonContainer.appendChild(scanButton);

            document.body.appendChild(buttonContainer);
            console.log('[Receipt Scanner] Button injected successfully');
        }
    }

    function openReceiptUpload() {
        // Create file input
        const fileInput = document.createElement('input');
        fileInput.type = 'file';
        fileInput.accept = 'image/*';
        fileInput.capture = 'environment';  // Use rear camera on mobile

        fileInput.addEventListener('change', handleReceiptUpload);
        fileInput.click();
    }

    async function handleReceiptUpload(event) {
        const file = event.target.files[0];
        if (!file) return;

        console.log('[Receipt Scanner] Processing file:', file.name);

        // Show loading state
        showNotification('Processing receipt...', 'info');

        try {
            // Get settings
            const settings = await chrome.storage.sync.get(['ocrServer', 'accountId']);

            if (!settings.ocrServer || !settings.accountId) {
                throw new Error('Please configure OCR server and account ID in extension settings');
            }

            // Prepare form data
            const formData = new FormData();
            formData.append('file', file);
            formData.append('account_id', settings.accountId);

            // Upload to OCR server
            const response = await fetch(`${settings.ocrServer}/api/receipts/process`, {
                method: 'POST',
                body: formData
            });

            if (!response.ok) {
                throw new Error(`Server error: ${response.statusText}`);
            }

            const result = await response.json();

            console.log('[Receipt Scanner] Processing result:', result);

            // Show success message
            if (result.status === 'matched') {
                showNotification(`✓ Receipt matched to existing transaction (${result.receipt_data.merchant})`, 'success');
            } else if (result.status === 'created') {
                showNotification(`✓ New transaction created for ${result.receipt_data.merchant}`, 'success');
            } else {
                showNotification(`Receipt processed. ${result.message}`, 'info');
            }

            // Refresh the page to show updated transaction
            setTimeout(() => {
                window.location.reload();
            }, 2000);

        } catch (error) {
            console.error('[Receipt Scanner] Error:', error);
            showNotification(`Error: ${error.message}`, 'error');
        }
    }

    function showNotification(message, type) {
        // Create notification element
        let notification = document.getElementById('receipt-scanner-notification');

        if (!notification) {
            notification = document.createElement('div');
            notification.id = 'receipt-scanner-notification';
            document.body.appendChild(notification);
        }

        notification.textContent = message;
        notification.className = `receipt-notification ${type}`;
        notification.style.display = 'block';

        // Auto-hide after 5 seconds
        setTimeout(() => {
            notification.style.display = 'none';
        }, 5000);
    }

    function observePageChanges() {
        // Re-inject button if page content changes (SPA navigation)
        const observer = new MutationObserver((mutations) => {
            if (!document.getElementById('receipt-scan-button')) {
                injectReceiptButton();
            }
        });

        observer.observe(document.body, {
            childList: true,
            subtree: true
        });
    }
})();
