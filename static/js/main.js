document.addEventListener('DOMContentLoaded', function () {

    // Авто-закрытие алертов через 4 сек
    setTimeout(function () {
        document.querySelectorAll('.alert-modern').forEach(function (el) {
            bootstrap.Alert.getOrCreateInstance(el).close();
        });
    }, 4000);

    // Мобильный sidebar
    const menuToggle = document.getElementById('menuToggle');
    const sidebar    = document.getElementById('sidebar');
    const overlay    = document.getElementById('sidebarOverlay');

    if (menuToggle && sidebar) {
        menuToggle.addEventListener('click', function () {
            sidebar.classList.toggle('show');
            if (overlay) overlay.style.display = sidebar.classList.contains('show') ? 'block' : 'none';
        });
    }

    // Дефолтная дата в форме транзакции
    const dateInput = document.getElementById('id_date');
    if (dateInput && !dateInput.value) {
        dateInput.value = new Date().toISOString().split('T')[0];
    }

});