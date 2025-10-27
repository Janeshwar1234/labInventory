/* frontend-api.js
   Handles all API communication with the Django backend
*/

// Authentication Functions
async function handleLogin(email, password) {
    const formData = new FormData();
    formData.append('email', email);
    formData.append('password', password);
    formData.append('csrfmiddlewaretoken', getCsrfToken());

    const response = await fetch('/login/', {
        method: 'POST',
        body: formData
    });

    if (response.ok) {
        window.location.href = '/dashboard/';
    } else {
        const data = await response.json();
        throw new Error(data.error || 'Login failed');
    }
}

async function handleSignup(name, email, password) {
    const formData = new FormData();
    formData.append('name', name);
    formData.append('email', email);
    formData.append('password', password);
    formData.append('csrfmiddlewaretoken', getCsrfToken());

    const response = await fetch('/signup/', {
        method: 'POST',
        body: formData
    });

    if (response.ok) {
        alert('Account created successfully! Redirecting to login...');
        window.location.href = '/login_signup/';
    } else {
        const data = await response.json();
        throw new Error(data.error || 'Signup failed');
    }
}

function getCsrfToken() {
    return document.querySelector('[name=csrfmiddlewaretoken]')?.value || '';
}

// Lab Management Functions
async function createLab(labData) {
    const response = await fetch('/api/create_lab/', {
        method: 'POST',
        headers: {
            'Content-Type': 'application/json',
            'X-CSRFToken': getCsrfToken()
        },
        body: JSON.stringify(labData)
    });

    const data = await response.json();
    
    if (response.ok && data.success) {
        return data;
    } else {
        throw new Error(data.message || 'Failed to create lab');
    }
}

async function updateLab(labId, labData) {
    const response = await fetch(`/api/create_lab/`, {
        method: 'POST',
        headers: {
            'Content-Type': 'application/json',
            'X-CSRFToken': getCsrfToken()
        },
        body: JSON.stringify(labData)
    });

    const data = await response.json();
    
    if (response.ok && data.success) {
        return data;
    } else {
        throw new Error(data.message || 'Failed to update lab');
    }
}

async function fetchLabs() {
    const response = await fetch('/api/inventory/');
    
    if (!response.ok) {
        throw new Error('Failed to fetch labs');
    }
    
    return await response.json();
}

async function fetchLab(labId) {
    const labs = await fetchLabs();
    const lab = labs.find(l => l.id == labId || l.LAB_NAME === labId);
    return lab;
}

async function downloadLabData(format) {
    window.location.href = `/download_data/?format=${format}`;
}

// Utility Functions
function showMessage(title, text, type = 'info') {
    // This function should be defined in your HTML templates
    if (typeof window.showMessage !== 'undefined') {
        window.showMessage(title, text);
    } else {
        console.log(`${title}: ${text}`);
        alert(`${title}\n\n${text}`);
    }
}

function hideMessage() {
    // This function should be defined in your HTML templates
    if (typeof window.hideMessage !== 'undefined') {
        window.hideMessage();
    }
}

// Export functions for use in HTML files
window.handleLogin = handleLogin;
window.handleSignup = handleSignup;
window.createLab = createLab;
window.updateLab = updateLab;
window.fetchLabs = fetchLabs;
window.fetchLab = fetchLab;
window.downloadLabData = downloadLabData;
window.showMessage = showMessage;
window.hideMessage = hideMessage;

