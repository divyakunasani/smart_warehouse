document.addEventListener('DOMContentLoaded', function () {
  const modal = document.getElementById('action-modal');
  const buttons = document.querySelectorAll('[data-modal]');
  const filterButtons = document.querySelectorAll('.filter-btn');
  const rows = document.querySelectorAll('tr[data-filter-group]');

  const openModal = (label) => {
    if (!modal) return;
    const input = modal.querySelector('input');
    if (input) input.value = label;
    modal.classList.remove('hidden');
    modal.setAttribute('aria-hidden', 'false');
  };

  const closeModal = () => {
    if (!modal) return;
    modal.classList.add('hidden');
    modal.setAttribute('aria-hidden', 'true');
  };

  buttons.forEach((button) => {
    button.addEventListener('click', () => openModal(button.dataset.modal));
  });

  document.querySelectorAll('[data-close="modal"]').forEach((element) => {
    element.addEventListener('click', closeModal);
  });

  modal?.addEventListener('submit', (event) => {
    event.preventDefault();
    closeModal();
  });

  filterButtons.forEach((button) => {
    button.addEventListener('click', () => {
      const currentFilter = button.dataset.filter;
      filterButtons.forEach((btn) => btn.classList.toggle('active', btn === button));

      rows.forEach((row) => {
        const group = row.dataset.filterGroup;
        const visible = currentFilter === 'all' || group === currentFilter || (currentFilter === 'urgent' && group === 'urgent') || (currentFilter === 'high' && group === 'high') || (currentFilter === 'medium' && group === 'medium');
        row.style.display = visible ? '' : 'none';
      });
    });
  });
});
