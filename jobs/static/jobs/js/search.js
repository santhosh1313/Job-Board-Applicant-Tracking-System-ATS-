document.addEventListener('DOMContentLoaded', function () {
    const keywordInput = document.getElementById('keywordSearch');
    const locationSelect = document.getElementById('locationFilter');
    const skillButtons = document.querySelectorAll('.skill-tag');
    const jobCards = document.querySelectorAll('.job-card-wrapper');
    const noResults = document.getElementById('noResults');
    const jobCount = document.getElementById('jobCount');

    let activeSkill = '';

    function applyFilters() {
        const keyword = keywordInput.value.trim().toLowerCase();
        const location = locationSelect.value;
        let visibleCount = 0;

        jobCards.forEach(function (card) {
            const title = card.dataset.title || '';
            const cardLocation = card.dataset.location || '';
            const skills = card.dataset.skills || '';

            const matchesKeyword = !keyword || title.includes(keyword);
            const matchesLocation = !location || cardLocation === location;
            const matchesSkill = !activeSkill || skills.includes(activeSkill.toLowerCase());

            const isVisible = matchesKeyword && matchesLocation && matchesSkill;
            card.style.display = isVisible ? '' : 'none';
            if (isVisible) visibleCount++;
        });

        noResults.classList.toggle('d-none', visibleCount !== 0);
        jobCount.textContent = visibleCount + ' job' + (visibleCount === 1 ? '' : 's') + ' found';
    }

    keywordInput.addEventListener('input', applyFilters);
    locationSelect.addEventListener('change', applyFilters);

    skillButtons.forEach(function (btn) {
        btn.addEventListener('click', function () {
            const skill = btn.dataset.skill;
            if (activeSkill === skill) {
                activeSkill = '';
                btn.classList.remove('active');
            } else {
                skillButtons.forEach(b => b.classList.remove('active'));
                activeSkill = skill;
                btn.classList.add('active');
            }
            applyFilters();
        });
    });

    applyFilters();
});