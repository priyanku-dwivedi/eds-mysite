/**
 * Modal content block
 *
 * Variants (block name in first row / section):
 * - Default: "Modal Content" — title + "View details" opens a dialog.
 * - Accordion: "Modal Content Accordion" — title always visible; click to expand body inline.
 *
 * Authoring (table, 2+ rows):
 *
 * Label | Value:
 * - Row 1: Title | heading text
 * - Row 2: Body | description / rich content
 *
 * Single column per row (no labels):
 * - Row 1: heading, Row 2+: body
 */

/**
 * When a row has 2+ cells, treat the first as the property label (Title, Body, …)
 * and use only the remaining cells as content. Single-cell rows use the whole cell.
 * @param {HTMLElement} row
 * @returns {HTMLElement[]}
 */
function getValueCells(row) {
  const cells = [...row.children];
  if (cells.length === 0) return [];
  if (cells.length === 1) return cells;
  return cells.slice(1);
}

/**
 * @param {HTMLElement} block
 * @returns {boolean}
 */
function isAccordionVariant(block) {
  return block.classList.contains('accordion')
    || block.classList.contains('accordian');
}

/**
 * @param {HTMLElement} inner
 * @param {HTMLElement} titleWrap
 * @param {HTMLElement[]} contentRows
 */
function decorateAccordion(inner, titleWrap, contentRows) {
  const details = document.createElement('details');
  details.className = 'modal-content__accordion';

  const summary = document.createElement('summary');
  summary.className = 'modal-content__summary';
  summary.append(titleWrap);

  const panel = document.createElement('div');
  panel.className = 'modal-content__panel';
  contentRows.forEach((row) => {
    getValueCells(row).forEach((cell) => {
      panel.append(cell);
    });
    row.remove();
  });

  details.append(summary, panel);
  inner.append(details);
}

/**
 * @param {HTMLElement} inner
 * @param {HTMLElement} titleWrap
 * @param {HTMLElement[]} contentRows
 */
function decorateModal(inner, titleWrap, contentRows) {
  const openBtn = document.createElement('button');
  openBtn.type = 'button';
  openBtn.className = 'modal-content__open';
  openBtn.textContent = 'View details';
  openBtn.setAttribute('aria-haspopup', 'dialog');

  const dialog = document.createElement('dialog');
  dialog.className = 'modal-content__dialog';
  dialog.setAttribute('aria-modal', 'true');

  const closeBtn = document.createElement('button');
  closeBtn.type = 'button';
  closeBtn.className = 'modal-content__close';
  closeBtn.setAttribute('aria-label', 'Close dialog');
  closeBtn.textContent = '\u00d7';

  const dialogHeader = document.createElement('div');
  dialogHeader.className = 'modal-content__header';

  const dialogHeading = document.createElement('div');
  dialogHeading.className = 'modal-content__dialog-title';
  const uid = typeof crypto !== 'undefined' && typeof crypto.randomUUID === 'function'
    ? crypto.randomUUID()
    : `modal-${Math.random().toString(36).slice(2, 11)}`;
  dialogHeading.id = `modal-content-title-${uid}`;
  dialogHeading.append(titleWrap.cloneNode(true));
  dialog.setAttribute('aria-labelledby', dialogHeading.id);

  dialogHeader.append(closeBtn, dialogHeading);

  const dialogBody = document.createElement('div');
  dialogBody.className = 'modal-content__body';
  contentRows.forEach((row) => {
    getValueCells(row).forEach((cell) => {
      dialogBody.append(cell);
    });
    row.remove();
  });

  dialog.append(dialogHeader, dialogBody);

  const trigger = document.createElement('div');
  trigger.className = 'modal-content__trigger';
  trigger.append(titleWrap, openBtn);

  inner.append(trigger, dialog);

  openBtn.addEventListener('click', () => {
    if (typeof dialog.showModal === 'function') {
      dialog.showModal();
    }
  });

  closeBtn.addEventListener('click', () => {
    dialog.close();
  });

  dialog.addEventListener('click', (e) => {
    if (e.target === dialog) {
      dialog.close();
    }
  });
}

export default function decorate(block) {
  const rows = [...block.children];
  if (rows.length < 2) {
    block.classList.add('modal-content--incomplete');
    return;
  }

  const titleRow = rows[0];
  const contentRows = rows.slice(1);

  const inner = document.createElement('div');
  inner.className = 'modal-content__inner';

  const titleWrap = document.createElement('div');
  titleWrap.className = 'modal-content__title';
  getValueCells(titleRow).forEach((cell) => {
    titleWrap.append(cell);
  });
  titleRow.remove();

  if (isAccordionVariant(block)) {
    decorateAccordion(inner, titleWrap, contentRows);
  } else {
    decorateModal(inner, titleWrap, contentRows);
  }

  block.replaceChildren(inner);
}
