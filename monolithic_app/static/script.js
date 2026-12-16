document.addEventListener("click", (event) => {
    const stepButton = event.target.closest("[data-quantity-step]");
    if (stepButton) {
        const quantity = stepButton.closest(".quantity-form")?.querySelector('input[name="quantity"]');
        if (quantity) {
            const step = Number(stepButton.dataset.quantityStep);
            const current = Number.parseInt(quantity.value, 10) || 1;
            quantity.value = String(Math.max(1, Math.min(99, current + step)));
        }
    }

    const confirmButton = event.target.closest("[data-confirm]");
    if (confirmButton && !window.confirm(confirmButton.dataset.confirm)) {
        event.preventDefault();
    }
});