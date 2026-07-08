document.addEventListener('DOMContentLoaded', () => {
    const nativeSelect = document.getElementById('pays');
    if (!nativeSelect) return;

    // 1. Populate native select from PAYS_LISTE (defined in countries.js)
    if (typeof PAYS_LISTE !== 'undefined') {
        PAYS_LISTE.forEach(p => {
            const opt = document.createElement('option');
            opt.value = p.nom;
            opt.textContent = p.nom;
            nativeSelect.appendChild(opt);
        });
    }

    // 2. Create custom searchable dropdown elements
    const wrapper = document.createElement('div');
    wrapper.className = 'custom-select-wrapper';
    
    const trigger = document.createElement('div');
    trigger.className = 'custom-select-trigger';
    trigger.setAttribute('tabindex', '0');
    trigger.setAttribute('role', 'combobox');
    trigger.setAttribute('aria-expanded', 'false');
    trigger.setAttribute('aria-haspopup', 'listbox');
    trigger.innerHTML = '<span class="custom-select-value">Sélectionnez un pays *</span><i class="ph ph-caret-down custom-select-caret"></i>';

    const dropdown = document.createElement('div');
    dropdown.className = 'custom-select-dropdown';

    const searchInput = document.createElement('input');
    searchInput.type = 'text';
    searchInput.className = 'custom-select-search';
    searchInput.placeholder = 'Rechercher un pays...';
    searchInput.setAttribute('aria-label', 'Rechercher un pays');
    searchInput.setAttribute('autocomplete', 'off');

    const optionsContainer = document.createElement('div');
    optionsContainer.className = 'custom-select-options';
    optionsContainer.setAttribute('role', 'listbox');

    dropdown.appendChild(searchInput);
    dropdown.appendChild(optionsContainer);
    wrapper.appendChild(trigger);
    wrapper.appendChild(dropdown);

    // Hide native select visually but keep it for validation & submission
    nativeSelect.style.position = 'absolute';
    nativeSelect.style.width = '1px';
    nativeSelect.style.height = '1px';
    nativeSelect.style.padding = '0';
    nativeSelect.style.margin = '-1px';
    nativeSelect.style.overflow = 'hidden';
    nativeSelect.style.clip = 'rect(0, 0, 0, 0)';
    nativeSelect.style.border = '0';
    nativeSelect.setAttribute('tabindex', '-1');

    nativeSelect.parentNode.insertBefore(wrapper, nativeSelect);

    // Populate custom options list
    function populateOptions(filterText = '') {
        optionsContainer.innerHTML = '';
        const searchVal = filterText.toLowerCase().normalize("NFD").replace(/[\u0300-\u036f]/g, "");
        
        let count = 0;
        Array.from(nativeSelect.options).forEach((opt, index) => {
            if (index === 0) return; // Skip placeholder
            
            const normalizedNom = opt.text.normalize("NFD").replace(/[\u0300-\u036f]/g, "").toLowerCase();
            const matches = normalizedNom.includes(searchVal);

            if (matches) {
                const item = document.createElement('div');
                item.className = 'custom-select-option';
                if (nativeSelect.value === opt.value) {
                    item.classList.add('selected');
                }
                item.setAttribute('role', 'option');
                item.setAttribute('data-value', opt.value);
                item.textContent = opt.text;

                item.addEventListener('click', () => {
                    selectOption(opt.value, opt.text);
                    closeDropdown();
                });

                optionsContainer.appendChild(item);
                count++;
            }
        });

        if (count === 0) {
            const noResult = document.createElement('div');
            noResult.className = 'custom-select-no-results';
            noResult.textContent = 'Aucun pays trouvé';
            optionsContainer.appendChild(noResult);
        }
    }

    function selectOption(value, text) {
        nativeSelect.value = value;
        // Trigger native change event
        nativeSelect.dispatchEvent(new Event('change', { bubbles: true }));
        
        trigger.querySelector('.custom-select-value').textContent = text;
        trigger.querySelector('.custom-select-value').classList.add('has-value');
        
        // Highlight in dropdown
        Array.from(optionsContainer.children).forEach(el => {
            if (el.getAttribute('data-value') === value) {
                el.classList.add('selected');
            } else {
                el.classList.remove('selected');
            }
        });
    }

    function openDropdown() {
        wrapper.classList.add('open');
        trigger.setAttribute('aria-expanded', 'true');
        populateOptions();
        searchInput.value = '';
        setTimeout(() => searchInput.focus(), 50);
    }

    function closeDropdown() {
        wrapper.classList.remove('open');
        trigger.setAttribute('aria-expanded', 'false');
    }

    // Toggle dropdown on trigger click
    trigger.addEventListener('click', (e) => {
        if (wrapper.classList.contains('open')) {
            closeDropdown();
        } else {
            openDropdown();
        }
    });

    // Keyboard navigation on trigger
    trigger.addEventListener('keydown', (e) => {
        if (e.key === 'Enter' || e.key === ' ' || e.key === 'ArrowDown') {
            e.preventDefault();
            openDropdown();
        }
    });

    // Keyboard navigation inside search & options
    wrapper.addEventListener('keydown', (e) => {
        if (!wrapper.classList.contains('open')) return;

        const options = Array.from(optionsContainer.querySelectorAll('.custom-select-option'));
        const active = optionsContainer.querySelector('.custom-select-option.active');
        let index = options.indexOf(active);

        if (e.key === 'ArrowDown') {
            e.preventDefault();
            if (index < options.length - 1) {
                if (active) active.classList.remove('active');
                options[index + 1].classList.add('active');
                options[index + 1].scrollIntoView({ block: 'nearest' });
            } else if (index === -1 && options.length > 0) {
                options[0].classList.add('active');
            }
        } else if (e.key === 'ArrowUp') {
            e.preventDefault();
            if (index > 0) {
                if (active) active.classList.remove('active');
                options[index - 1].classList.add('active');
                options[index - 1].scrollIntoView({ block: 'nearest' });
            }
        } else if (e.key === 'Enter') {
            e.preventDefault();
            if (active) {
                selectOption(active.getAttribute('data-value'), active.textContent);
                closeDropdown();
                trigger.focus();
            }
        } else if (e.key === 'Escape') {
            closeDropdown();
            trigger.focus();
        }
    });

    // Filter list on search input
    searchInput.addEventListener('input', (e) => {
        populateOptions(e.target.value);
    });

    // Click outside to close dropdown
    document.addEventListener('click', (e) => {
        if (!wrapper.contains(e.target)) {
            closeDropdown();
        }
    });

    // Handle native form validation styling (required fields)
    const form = nativeSelect.closest('form');
    if (form) {
        form.addEventListener('submit', (e) => {
            if (!nativeSelect.value) {
                wrapper.classList.add('invalid');
            } else {
                wrapper.classList.remove('invalid');
            }
        });
    }

    nativeSelect.addEventListener('change', () => {
        if (nativeSelect.value) {
            wrapper.classList.remove('invalid');
        }
    });
});
