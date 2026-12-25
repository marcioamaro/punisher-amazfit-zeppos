import ui from '@zos/ui'
import { getScene, SCENE_AOD } from '@zos/app'
import { getDeviceInfo } from '@zos/device'

let WIDTH = 466
let HEIGHT = 466
let round = true

function updateScreenSize() {
  // Keep a valid round layout if device information is unavailable on startup.
  try {
    const info = getDeviceInfo()
    const width = Number(info && info.width)
    const height = Number(info && info.height)
    if (Number.isFinite(width) && width > 0 && Number.isFinite(height) && height > 0) {
      WIDTH = width
      HEIGHT = height
    } else {
      WIDTH = 466
      HEIGHT = 466
    }
  } catch (error) {
    WIDTH = 466
    HEIGHT = 466
  }
  round = WIDTH === 466 && HEIGHT === 466
}

function image(src, w = WIDTH, h = HEIGHT) {
  ui.createWidget(ui.widget.IMG, {
    x: 0,
    y: 0,
    w,
    h,
    src,
  })
}

function buildFace(aod) {
  if (aod) image(round ? 'gemini-aod-background-round.png' : 'aod-background.png')
  else image(round ? 'gemini-background-round.png' : 'background.png')

  const digitArray = Array.from(
    { length: 10 },
    (_, n) => `digits/${aod ? 'aod/' : ''}${n}.png`,
  )
  const scaleX = round ? WIDTH / 466 : WIDTH / 390
  const scaleY = round ? HEIGHT / (round ? 466 : 450) : HEIGHT / 450

  ui.createWidget(ui.widget.IMG_TIME, {
    hour_zero: 1,
    hour_startX: round ? 246 : Math.round(220 * scaleX),
    hour_startY: round ? 78 : Math.round(82 * scaleY),
    hour_array: digitArray,
    hour_space: round ? 2 : Math.round(2 * scaleX),
    hour_align: ui.align.LEFT,
    minute_zero: 1,
    minute_startX: round ? 246 : Math.round(220 * scaleX),
    minute_startY: round ? 239 : Math.round(230 * scaleY),
    minute_array: digitArray,
    minute_space: round ? 2 : Math.round(2 * scaleX),
    minute_align: ui.align.LEFT,
    minute_follow: 0,
  })
}

WatchFace({
  build() {
    updateScreenSize()

    ui.createWidget(ui.widget.WIDGET_DELEGATE, {
      resume_call: () => {},
    })

    buildFace(getScene() === SCENE_AOD)
  },
})
