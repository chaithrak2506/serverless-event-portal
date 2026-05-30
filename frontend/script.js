// API Gateway URL (we'll update this after deployment)
const API_URL = 'https://dvh7fk06t8.execute-api.ap-south-1.amazonaws.com/prod/registrations';document.getElementById('registrationForm').addEventListener('submit', async (e) => {
    e.preventDefault();

    // Get form data
    const formData = {
        name: document.getElementById('name').value,
        email: document.getElementById('email').value,
        phone: document.getElementById('phone').value,
        company: document.getElementById('company').value || 'N/A',
        eventDate: document.getElementById('eventDate').value,
        ticketType: document.getElementById('ticketType').value,
        registeredAt: new Date().toISOString()
    };

    console.log('Submitting:', formData);

    try {
        // Show loading state
        const submitBtn = document.querySelector('.submit-btn');
        submitBtn.disabled = true;
        submitBtn.textContent = 'Registering...';

        // Call API
        const response = await fetch(API_URL, {
            method: 'POST',
            headers: {
                'Content-Type': 'application/json'
            },
            body: JSON.stringify(formData)
        });

        if (!response.ok) {
            throw new Error(`HTTP error! status: ${response.status}`);
        }

        const data = await response.json();
        console.log('Success:', data);

        // Show success message
        document.getElementById('registrationForm').style.display = 'none';
        document.getElementById('successMessage').style.display = 'block';

    } catch (error) {
        console.error('Error:', error);
        
        // Show error message
        document.getElementById('errorMessage').style.display = 'block';
        document.getElementById('errorText').textContent = 
            'Registration failed: ' + error.message + '. Please try again.';

        // Reset button
        const submitBtn = document.querySelector('.submit-btn');
        submitBtn.disabled = false;
        submitBtn.textContent = 'Register Now';
    }
});

// Reset form function
function resetForm() {
    document.getElementById('registrationForm').reset();
    document.getElementById('registrationForm').style.display = 'flex';
    document.getElementById('successMessage').style.display = 'none';
    document.getElementById('errorMessage').style.display = 'none';
}

// Log page load
console.log('Event Registration Portal loaded');
console.log('API URL:', API_URL);