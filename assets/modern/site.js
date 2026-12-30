const terminal = document.querySelector('[data-trace]');

if (terminal) {
  const tabs = terminal.querySelector('.trace-tabs');
  const panels = Array.from(terminal.querySelectorAll('.trace'));
  const units = terminal.closest('.bench').querySelectorAll('[data-unit]');

  tabs.setAttribute('role', 'tablist');
  const buttons = panels.map((panel) => {
    const button = document.createElement('button');
    button.type = 'button';
    button.id = `${panel.id}-tab`;
    button.textContent = panel.querySelector('h3').textContent;
    button.setAttribute('role', 'tab');
    button.setAttribute('aria-controls', panel.id);
    panel.setAttribute('role', 'tabpanel');
    panel.setAttribute('aria-labelledby', button.id);
    tabs.append(button);
    return button;
  });

  function select(index, focus = false) {
    buttons.forEach((button, position) => {
      const active = position === index;
      button.setAttribute('aria-selected', String(active));
      button.tabIndex = active ? 0 : -1;
      panels[position].toggleAttribute('data-active', active);
    });
    units.forEach((unit) => {
      unit.classList.toggle('active', unit.dataset.unit === panels[index].dataset.lights);
    });
    if (focus) buttons[index].focus();
  }

  buttons.forEach((button, index) => {
    button.addEventListener('click', () => select(index));
    button.addEventListener('keydown', (event) => {
      const destinations = {
        ArrowLeft: (index + buttons.length - 1) % buttons.length,
        ArrowRight: (index + 1) % buttons.length,
        Home: 0,
        End: buttons.length - 1,
      };

      if (!Object.hasOwn(destinations, event.key)) return;
      event.preventDefault();
      select(destinations[event.key], true);
    });
  });

  const directPanel = panels.findIndex((panel) => `#${panel.id}` === location.hash);
  const start = panels.findIndex((panel) => panel.hasAttribute('data-start'));
  select(directPanel < 0 ? Math.max(start, 0) : directPanel);
  tabs.hidden = false;
  terminal.classList.add('ready');
}
