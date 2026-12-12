// ---------------------------------------------------------------
// FORM CONFIG: Web3Forms (https://web3forms.com)
// Paste the access key you received by email between the quotes.
// Submissions are emailed to the address you registered the key with.
// The key is meant to be public; it can only send to that address.
// ---------------------------------------------------------------
const WEB3FORMS_ACCESS_KEY = "7c1c188e-5f9f-479e-8240-d0346db4635f";

// Form messages per page language (<html lang="...">)
const LANG = (document.documentElement.lang || 'nl').slice(0, 2);
const MSG = {
  nl: {
    name: 'Vul je naam in.',
    email: 'Vul een geldig e-mailadres in.',
    postcode: 'Vul een geldige Belgische postcode in (4 cijfers).',
    consent: 'Geef toestemming zodat we je kunnen contacteren.',
    failed: 'Er ging iets mis bij het versturen. Probeer het later opnieuw.'
  },
  en: {
    name: 'Please enter your name.',
    email: 'Please enter a valid email address.',
    postcode: 'Please enter a valid Belgian postcode (4 digits).',
    consent: 'Please give your consent so we can contact you.',
    failed: 'Something went wrong while sending. Please try again later.'
  },
  fr: {
    name: 'Veuillez indiquer votre nom.',
    email: 'Veuillez indiquer une adresse e-mail valide.',
    postcode: 'Veuillez indiquer un code postal belge valide (4 chiffres).',
    consent: 'Veuillez donner votre accord pour que nous puissions vous contacter.',
    failed: 'Un problème est survenu lors de l\u2019envoi. Veuillez réessayer plus tard.'
  }
};
const T = MSG[LANG] || MSG.nl;

document.getElementById('year').textContent = new Date().getFullYear();

// Sticky header border
const header = document.querySelector('header.site');
const onScroll = () => header.classList.toggle('scrolled', window.scrollY > 8);
window.addEventListener('scroll', onScroll, { passive: true }); onScroll();

// Reveal on scroll
const io = 'IntersectionObserver' in window ? new IntersectionObserver((entries) => {
  entries.forEach(e => { if (e.isIntersecting) { e.target.classList.add('in'); io.unobserve(e.target); } });
}, { threshold: 0.12 }) : null;
document.querySelectorAll('.reveal').forEach(el => io ? io.observe(el) : el.classList.add('in'));

// Record where the visitor came from (UTM / referrer) for interest testing
const params = new URLSearchParams(location.search);
const utm = ['utm_source','utm_medium','utm_campaign','utm_content'].map(k => params.get(k) ? `${k}=${params.get(k)}` : null).filter(Boolean).join('&');
document.getElementById('f-source').value = utm || document.referrer || 'direct';

// Form submission
const form = document.getElementById('lead-form');
const errBox = document.getElementById('f-error');
const submitBtn = document.getElementById('f-submit');

function showError(msg) { errBox.textContent = msg; errBox.className = 'form-msg error'; }

form.addEventListener('submit', async (e) => {
  e.preventDefault();
  errBox.className = 'form-msg';

  const name = form.naam.value.trim();
  const email = form.email.value.trim();
  const pc = form.postcode.value.trim();
  if (!name) return showError(T.name), form.naam.focus();
  if (!/^\S+@\S+\.\S+$/.test(email)) return showError(T.email), form.email.focus();
  if (!/^\d{4}$/.test(pc)) return showError(T.postcode), form.postcode.focus();
  if (!form.toestemming.checked) return showError(T.consent);

  submitBtn.disabled = true;
  submitBtn.style.opacity = .7;
  const data = new FormData(form);

  try {
    if (!WEB3FORMS_ACCESS_KEY) {
      if (location.protocol !== 'file:') throw new Error('Web3Forms access key ontbreekt');
      // Local preview without a key: nothing is sent, just show the confirmation.
      console.info('Voorbeeldmodus, aanvraag niet verstuurd:', Object.fromEntries(data));
    } else {
      data.append('access_key', WEB3FORMS_ACCESS_KEY);
      const r = await fetch('https://api.web3forms.com/submit', {
        method: 'POST', body: data, headers: { 'Accept': 'application/json' }
      });
      const json = await r.json().catch(() => ({}));
      if (!r.ok || !json.success) throw new Error(json.message || r.status);
    }
    document.getElementById('form-body').hidden = true;
    document.getElementById('form-success').hidden = false;
    form.scrollIntoView({ behavior: 'smooth', block: 'center' });
  } catch (err) {
    console.error('Formulier niet verstuurd:', err);
    showError(T.failed);
    submitBtn.disabled = false;
    submitBtn.style.opacity = 1;
  }
});
