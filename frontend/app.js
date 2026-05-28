document.addEventListener('DOMContentLoaded', () => {
    const form = document.getElementById('subscribe-form');
    const emailInput = document.getElementById('email');
    const submitBtn = document.getElementById('submit-btn');
    const btnText = document.querySelector('.btn-text');
    const loader = document.querySelector('.loader');
    const messageEl = document.getElementById('message');

    // Replace with your API Gateway endpoint once deployed
    const API_ENDPOINT = 'https://2nl6dfaif2.execute-api.us-east-1.amazonaws.com/subscribe';

    form.addEventListener('submit', async (e) => {
        e.preventDefault();

        const email = emailInput.value.trim();
        if (!email) return;

        // UI Loading state
        submitBtn.disabled = true;
        btnText.classList.add('hidden');
        loader.classList.remove('hidden');
        messageEl.className = 'message hidden';

        try {
            const response = await fetch(API_ENDPOINT, {
                method: 'POST',
                headers: {
                    'Content-Type': 'application/json',
                },
                body: JSON.stringify({ email })
            });

            const data = await response.json();
            
            if (!response.ok) {
                throw new Error(data.message || 'Subscription failed.');
            }

            // Success state
            messageEl.textContent = 'Successfully subscribed! Check your inbox.';
            messageEl.className = 'message success';
            emailInput.value = '';

        } catch (error) {
            // Error state
            messageEl.textContent = error.message || 'Something went wrong. Please try again.';
            messageEl.className = 'message error';
        } finally {
            // Restore UI
            submitBtn.disabled = false;
            btnText.classList.remove('hidden');
            loader.classList.add('hidden');
        }
    });
});
