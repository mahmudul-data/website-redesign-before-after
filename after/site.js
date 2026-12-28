// "Open now" uses the visitor's clock
const HOURS = [null, [8, 18], [8, 18], [8, 18], [8, 18], [8, 18], [9, 13]];
const now = new Date(), today = HOURS[now.getDay()], h = now.getHours() + now.getMinutes() / 60;
document.getElementById('open').textContent = !today ? 'Closed today' : h < today[0] ? `Opens today at ${today[0]}:00` : h < today[1] ? `Open now until ${today[1]}:00` : 'Closed for today';
document.querySelectorAll('#hours tr')[now.getDay() === 0 ? 2 : now.getDay() === 6 ? 1 : 0].classList.add('today');

const form = document.getElementById('form'), msg = document.getElementById('msg');
const iso = d => new Date(d - d.getTimezoneOffset() * 6e4).toISOString().slice(0, 10);
form.day.min = iso(now);
form.addEventListener('submit', e => {
  e.preventDefault();
  const day = form.day.value ? new Date(form.day.value + 'T12:00') : null;
  const errors = [[form.elements.name, form.elements.name.value.trim() ? '' : 'Please write your name.'], [form.plate, form.plate.value.trim() ? '' : 'Please write the number plate.'],
    [form.day, !day ? 'Please choose a day.' : form.day.value < form.day.min ? 'Please choose a day in the future.' : day.getDay() === 0 ? 'We are closed on Sundays. Please choose another day.' : '']];
  errors.forEach(([el, t]) => el.setAttribute('aria-invalid', !!t));
  const first = errors.find(([, t]) => t);
  msg.textContent = first ? first[1] : `${form.service.value} on ${day.toLocaleDateString('en', { weekday: 'long', day: 'numeric', month: 'long' })}. This is a sample, so nothing was sent.`;
  if (first) first[0].focus();
});
