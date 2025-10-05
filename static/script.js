// Animation athlétisme : silhouettes de coureurs qui traversent la page
function createRunner(color, delay) {
	const runner = document.createElement('div');
	runner.style.position = 'fixed';
	runner.style.bottom = '30px';
	runner.style.left = '-80px';
	runner.style.width = '60px';
	runner.style.height = '60px';
	runner.style.zIndex = '2';
	runner.style.opacity = '0.85';
	runner.style.transition = 'transform 0.2s';
	runner.innerHTML = `
		<svg width="60" height="60" viewBox="0 0 60 60" fill="none" xmlns="http://www.w3.org/2000/svg">
			<ellipse cx="30" cy="54" rx="18" ry="6" fill="#0002"/>
			<circle cx="30" cy="16" r="10" fill="${color}" stroke="#222" stroke-width="2"/>
			<rect x="27" y="26" width="6" height="18" rx="3" fill="${color}" stroke="#222" stroke-width="2"/>
			<rect x="20" y="32" width="6" height="18" rx="3" fill="${color}" stroke="#222" stroke-width="2" transform="rotate(-25 23 41)"/>
			<rect x="34" y="32" width="6" height="18" rx="3" fill="${color}" stroke="#222" stroke-width="2" transform="rotate(25 37 41)"/>
			<rect x="24" y="44" width="6" height="12" rx="3" fill="${color}" stroke="#222" stroke-width="2" transform="rotate(25 27 50)"/>
			<rect x="30" y="44" width="6" height="12" rx="3" fill="${color}" stroke="#222" stroke-width="2" transform="rotate(-25 33 50)"/>
		</svg>
	`;
	document.body.appendChild(runner);
	setTimeout(() => {
		let duration = 3500 + Math.random()*1200;
		runner.animate([
			{ left: '-80px' },
			{ left: 'calc(100vw + 80px)' }
		], {
			duration: duration,
			easing: 'ease-in-out'
		});
		runner.style.left = 'calc(100vw + 80px)';
		setTimeout(() => runner.remove(), duration);
	}, delay);
}

document.addEventListener('DOMContentLoaded', function() {
	// ...existing code...

	// Animation athlétisme : plusieurs coureurs traversent la page
	const runnerColors = ['#10b981', '#6366f1', '#f59e42', '#ef4444', '#4338ca'];
	for (let i = 0; i < 4; i++) {
		setTimeout(() => {
			createRunner(runnerColors[i % runnerColors.length], i * 1200 + 800);
		}, i * 1200 + 800);
	}
	// Relancer l'animation toutes les 12 secondes
	setInterval(() => {
		for (let i = 0; i < 4; i++) {
			setTimeout(() => {
				createRunner(runnerColors[i % runnerColors.length], i * 1200 + 800);
			}, i * 1200 + 800);
		}
	}, 12000);
});

document.addEventListener('DOMContentLoaded', function() {
	// Animation du titre principal avec dégradé animé
	const title = document.querySelector('h1');
	if (title) {
		title.style.transition = 'color 1s, text-shadow 1s, background 1s';
		title.style.background = 'linear-gradient(90deg, #6366f1, #4338ca)';
		title.style.webkitBackgroundClip = 'text';
		title.style.webkitTextFillColor = 'transparent';
		let toggle = false;
		setInterval(() => {
			toggle = !toggle;
			title.style.background = toggle ? 'linear-gradient(90deg, #4338ca, #6366f1)' : 'linear-gradient(90deg, #6366f1, #4338ca)';
		}, 1800);
	}

	// Apparition douce du tableau
	const table = document.querySelector('table');
	if (table) {
		table.style.opacity = '0';
		table.style.transform = 'translateY(30px)';
		setTimeout(() => {
			table.style.transition = 'opacity 1.2s, transform 1.2s';
			table.style.opacity = '1';
			table.style.transform = 'translateY(0)';
		}, 600);
		// Surbrillance du tableau au survol
		table.addEventListener('mouseover', function() {
			table.style.boxShadow = '0 8px 32px #6366f199';
		});
		table.addEventListener('mouseout', function() {
			table.style.boxShadow = '0 2px 12px #6366f133';
		});
	}

	// Effet rebond sur le bouton au clic
	const btn = document.querySelector('button[type="submit"]');
	if (btn) {
		btn.addEventListener('mousedown', function() {
			btn.style.transform = 'scale(0.93)';
			btn.style.boxShadow = '0 0 0 #6366f133';
		});
		btn.addEventListener('mouseup', function() {
			btn.style.transform = 'scale(1.08)';
			setTimeout(() => {
				btn.style.transform = 'scale(1)';
				btn.style.boxShadow = '0 2px 8px #6366f133';
			}, 180);
		});
	}

	// Message de bienvenue dynamique avec effet de couleur
	if (title) {
		setTimeout(() => {
			title.textContent = "Bienvenue et bonne chance à tous les clubs !";
			title.style.background = 'linear-gradient(90deg, #10b981, #6366f1)';
			setTimeout(() => {
				title.textContent = "Bienvenue sur le portail d'inscription GUDLFT !";
				title.style.background = 'linear-gradient(90deg, #6366f1, #4338ca)';
			}, 2500);
		}, 2500);
	}

	// Animation du fond (bulles flottantes)
	for (let i = 0; i < 12; i++) {
		let bubble = document.createElement('div');
		bubble.style.position = 'fixed';
		bubble.style.borderRadius = '50%';
		bubble.style.opacity = '0.18';
		bubble.style.background = 'radial-gradient(circle, #6366f1 60%, #4338ca 100%)';
		bubble.style.width = bubble.style.height = (30 + Math.random()*60) + 'px';
		bubble.style.left = (Math.random()*95) + 'vw';
		bubble.style.top = (Math.random()*90) + 'vh';
		bubble.style.zIndex = '0';
		document.body.appendChild(bubble);
		let speed = 0.5 + Math.random()*1.5;
		let dir = Math.random() > 0.5 ? 1 : -1;
		setInterval(() => {
			let top = parseFloat(bubble.style.top);
			top += dir * speed;
			if (top > 95 || top < 0) dir *= -1;
			bubble.style.top = top + 'vh';
		}, 60 + Math.random()*40);
	}
});
