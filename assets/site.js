function copyEmailAddress(email) {
            const tempInput = document.createElement('textarea');
            tempInput.value = email;
            tempInput.style.position = 'fixed';
            tempInput.style.opacity = '0';
            document.body.appendChild(tempInput);
            tempInput.select();
            try {
                document.execCommand('copy');
                const label = document.getElementById('copy-email-label');
                if (label) {
                    const original = label.textContent;
                    label.textContent = 'Copied!';
                    setTimeout(() => { label.textContent = original; }, 2200);
                }
            } catch (err) {
                // Fallback ignored
            }
            document.body.removeChild(tempInput);
        }

        /**
         * Filters teacher cards by selected language flag.
         */
        function filterByLanguage(language, clickedButton) {
            const pills = document.querySelectorAll('.flag-pill');
            const cards = document.querySelectorAll('.teacher-card');
            const clearBtn = document.getElementById('clear-filter-btn');
            const statusText = document.getElementById('filter-status-text');
            const emptyState = document.getElementById('empty-filter-state');
            const emptyTitle = document.getElementById('empty-state-title');

            pills.forEach(pill => {
                pill.classList.remove('bg-navy', 'text-white', 'border-navy');
                pill.classList.add('bg-white', 'text-navy', 'border-stone-200');
            });

            if (clickedButton) {
                clickedButton.classList.remove('bg-white', 'text-navy', 'border-stone-200');
                clickedButton.classList.add('bg-navy', 'text-white', 'border-navy');
            } else {
                const allBtn = document.querySelector('[data-lang="All"]');
                if (allBtn) {
                    allBtn.classList.remove('bg-white', 'text-navy', 'border-stone-200');
                    allBtn.classList.add('bg-navy', 'text-white', 'border-navy');
                }
            }

            if (language === 'All') {
                clearBtn.classList.add('hidden');
            } else {
                clearBtn.classList.remove('hidden');
            }

            cards.forEach(card => {
                const cardLangs = card.getAttribute('data-languages').split(',').map(s => s.trim());
                if (language === 'All' || cardLangs.includes(language)) {
                    card.classList.remove('hidden');
                } else {
                    card.classList.add('hidden');
                }
            });

            if (language === 'All') {
                statusText.textContent = 'Showing all independent educators in our network';
                emptyState.classList.add('hidden');
            } else {
                statusText.textContent = `Filtered by ${language}`;
                const totalVisible = Array.from(cards).filter(c => !c.classList.contains('hidden')).length;
                if (totalVisible === 0) {
                    emptyTitle.textContent = `No teachers currently listed for ${language}`;
                    emptyState.classList.remove('hidden');
                } else {
                    emptyState.classList.add('hidden');
                }
            }
        }

        function resetFilter() {
            filterByLanguage('All', null);
        }

        function openContactModal(name, languages, timezone, email) {
            document.getElementById('modal-teacher-name').textContent = name;
            document.getElementById('modal-teacher-meta').textContent = `${languages} • ${timezone}`;
            document.getElementById('modal-direct-email').textContent = email;
            document.getElementById('modal-confirmation').classList.add('hidden');

            const modal = document.getElementById('contact-modal');
            modal.classList.remove('hidden');
            modal.classList.add('flex');
        }

        function closeContactModal() {
            const modal = document.getElementById('contact-modal');
            modal.classList.add('hidden');
            modal.classList.remove('flex');
        }

        function handleInquirySubmit(event) {
            event.preventDefault();
            const value = id => document.getElementById(id).value;
            const email = document.getElementById('modal-direct-email').textContent;
            const subject = 'Lesson inquiry for ' + document.getElementById('modal-teacher-name').textContent;
            const body = value('student-message') + '\n\n' + value('student-name') + '\n' + value('student-email');
            window.location.href = 'mailto:' + email + '?subject=' + encodeURIComponent(subject) + '&body=' + encodeURIComponent(body);
            document.getElementById('modal-confirmation').classList.remove('hidden');
        }

        document.getElementById('contact-modal').addEventListener('click', function(e) {
            if (e.target === this) closeContactModal();
        });
        document.addEventListener('keydown', function(e) {
            if (e.key === 'Escape') closeContactModal();
        });
    
