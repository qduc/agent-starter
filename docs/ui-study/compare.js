for (const figure of document.querySelectorAll('figure')) {
  const image = figure.querySelector('img')
  const caption = figure.querySelector('figcaption')
  const zoom = figure.querySelector('.full')
  const picture = figure.querySelector('.picture')
  const options = figure.querySelector('.options')
  const dialog = document.createElement('dialog')
  dialog.setAttribute('aria-label',options.getAttribute('aria-label'))
  const place = document.createElement('div')
  place.className = 'placeholder'
  let opener
  function toggleZoom(event) {
    if (event.ctrlKey || event.metaKey || event.shiftKey || event.altKey) return
    event.preventDefault()
    if (dialog.open) return dialog.close()
    opener = event.currentTarget
    // A second activation can arrive before the queued close event.
    if (dialog.isConnected) {
      dialog.showModal()
      zoom.focus()
      return
    }
    // Keep the detail that prompted the zoom in view on small screens.
    const rect = image.getBoundingClientRect()
    const point = opener === picture && event.detail > 0
    const x = point ? (event.clientX - rect.left) / rect.width : 0.5
    const y = point ? (event.clientY - rect.top) / rect.height : 0.5
    place.style.height = figure.offsetHeight + 'px'
    figure.replaceWith(place)
    document.body.append(dialog)
    dialog.append(figure)
    zoom.textContent = 'Close ×'
    dialog.showModal()
    zoom.focus()
    picture.scrollLeft = picture.scrollWidth * x - picture.clientWidth / 2
    picture.scrollTop = picture.scrollHeight * y - picture.clientHeight / 2
  }
  dialog.addEventListener('close', () => {
    if (dialog.open || !dialog.isConnected) return
    place.replaceWith(figure)
    dialog.remove()
    zoom.textContent = 'Full size ↗'
    opener.focus({preventScroll:true})
  })
  if (dialog.showModal) {
    zoom.addEventListener('click',toggleZoom)
    picture.addEventListener('click',toggleZoom)
  }
  addControls(options, options.querySelectorAll('a'), link => {
    image.src = link.href
    image.alt = link.dataset.alt
    caption.textContent = link.dataset.caption
    picture.href = zoom.href = link.href
  })
}

// Keep the phone captures side by side only when there is room to read them.
for (const pair of document.querySelectorAll('.phones')) {
  const links = pair.querySelectorAll('a')
  const options = document.createElement('div')
  options.className = 'options'
  options.setAttribute('role', 'group')
  options.setAttribute('aria-label', pair.closest('section').querySelector('h2').textContent)
  addControls(options, links, selected => {
    for (const link of links) link.classList.toggle('selected', link === selected)
  })
  links[0].classList.add('selected')
  pair.prepend(options)
}

function addControls(options, links, select) {
  const buttons = []
  for (const link of links) {
    const button = document.createElement('button')
    button.type = 'button'
    button.textContent = link.textContent
    button.setAttribute('aria-pressed', String(buttons.length === 0))
    button.addEventListener('click', () => {
      for (const item of buttons) item.setAttribute('aria-pressed', String(item === button))
      select(link)
    })
    buttons.push(button)
  }
  options.replaceChildren(...buttons)
  options.addEventListener('keydown', event => {
    if (event.altKey || event.ctrlKey || event.metaKey || event.shiftKey) return
    if (event.key !== 'ArrowRight' && event.key !== 'ArrowLeft') return
    event.preventDefault()
    const step = event.key === 'ArrowRight' ? 1 : -1
    const next = buttons[(buttons.indexOf(event.target) + step + buttons.length) % buttons.length]
    next.focus()
    next.click()
  })
}
