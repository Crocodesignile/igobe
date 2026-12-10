// IGOBE detail pages: fade sections in as they arrive, and answer the reserve button with a "soon" notice.
const root = document.documentElement
root.classList.add('js')

// reveal on scroll
const items = [...document.querySelectorAll('[data-in]')]
if ('IntersectionObserver' in window) {
  const io = new IntersectionObserver((entries) => {
    for (const e of entries) {
      if (!e.isIntersecting) continue
      e.target.classList.add('is-in')
      io.unobserve(e.target)
    }
  }, { rootMargin: '0px 0px -8% 0px', threshold: 0.08 })
  items.forEach((el) => io.observe(el))
} else {
  items.forEach((el) => el.classList.add('is-in'))
}

// reserve: no checkout yet, so a short notice instead
const toast = document.querySelector('.toast')
let timer
document.querySelectorAll('[data-reserve]').forEach((btn) => {
  btn.addEventListener('click', () => {
    if (!toast) return
    toast.textContent = btn.dataset.reserve || '곧 오픈합니다.'
    toast.classList.add('is-on')
    clearTimeout(timer)
    timer = setTimeout(() => toast.classList.remove('is-on'), 2600)
  })
})
