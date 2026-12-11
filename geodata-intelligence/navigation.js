const navigation = document.querySelector('.site-header nav');

function closeMenus(except) {
  for (const menu of navigation.querySelectorAll('details[open]')) {
    if (menu !== except) menu.open = false;
  }
}

navigation.addEventListener('toggle', (event) => {
  if (event.target.open) closeMenus(event.target);
}, true);

document.addEventListener('click', (event) => {
  closeMenus(event.target.closest('details'));
});

document.addEventListener('focusin', (event) => {
  closeMenus(event.target.closest('details'));
});

navigation.addEventListener('keydown', (event) => {
  if (event.key !== 'Escape') return;
  const menu = navigation.querySelector('details[open]');
  if (!menu) return;
  menu.open = false;
  menu.querySelector('summary').focus();
});
