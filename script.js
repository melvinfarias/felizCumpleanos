const colors = ['#e60000', '#ff8000', '#ffff00', '#00ff00', '#0000ff', '#4b0082', '#9400d3'];

function createConfetti() {
    const confetti = document.createElement('div');
    confetti.classList.add('confetti');
    confetti.style.left = Math.random() * 100 + 'vw';
    confetti.style.animationDuration = Math.random() * 3 + 2 + 's';
    confetti.style.backgroundColor = colors[Math.floor(Math.random() * colors.length)];
    confetti.style.opacity = Math.random() * 0.8 + 0.2;
    confetti.style.width = Math.random() * 8 + 5 + 'px';
    confetti.style.height = confetti.style.width;
    document.body.appendChild(confetti);

    confetti.addEventListener('animationend', () => {
        confetti.remove();
    });
}

let confettiInterval = setInterval(createConfetti, 100);
setTimeout(() => {
    clearInterval(confettiInterval);
}, 5000);