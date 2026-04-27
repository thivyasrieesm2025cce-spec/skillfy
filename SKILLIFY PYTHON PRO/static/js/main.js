document.getElementById('getLessonBtn').addEventListener('click', async () => {
    const topic = document.getElementById('topic').value;
    const difficulty = document.getElementById('difficulty').value;
    const loader = document.getElementById('loader');
    const resultSection = document.getElementById('resultSection');
    const btn = document.getElementById('getLessonBtn');

    if (!topic) {
        alert('Please type a topic.');
        return;
    }

    loader.style.display = 'block';
    resultSection.style.display = 'none';
    btn.disabled = true;

    try {
        const response = await fetch('/get_lesson', {
            method: 'POST',
            headers: {
                'Content-Type': 'application/json'
            },
            body: JSON.stringify({ topic, difficulty })
        });

        const data = await response.json();

        if (response.ok) {
            document.getElementById('resTitle').innerText = data.skill_name;
            document.getElementById('resDifficulty').innerText = data.difficulty;
            document.getElementById('resDuration').innerText = data.duration;
            
            // Format content as points - using textContent for items to fix alignment/tag issues
            const contentDiv = document.getElementById('resContent');
            contentDiv.innerHTML = ''; // Clear old content
            const ul = document.createElement('ul');
            const points = data.content.split('|');
            
            points.forEach(p => {
                const li = document.createElement('li');
                li.textContent = p.trim(); // This fixes the tag hiding/alignment issue
                ul.appendChild(li);
            });
            contentDiv.appendChild(ul);
            
            // Handle Video
            const videoContainer = document.getElementById('videoContainer');
            const videoIframe = document.getElementById('lessonVideo');
            if (data.video_url) {
                videoIframe.src = data.video_url;
                videoContainer.style.display = 'block';
            } else {
                videoContainer.style.display = 'none';
            }

            resultSection.style.display = 'block';
            resultSection.scrollIntoView({ behavior: 'smooth' });
        } else {
            alert(data.error || 'Oops! Something went wrong.');
        }
    } catch (error) {
        console.error('Error:', error);
        alert('Could not connect to the server.');
    } finally {
        loader.style.display = 'none';
        btn.disabled = false;
    }
});
