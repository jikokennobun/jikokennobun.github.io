(() => {
  "use strict";

  const STORAGE_KEY = "simple-memo-notes-v1";
  const SAVE_DELAY = 350;

  const elements = {
    list: document.querySelector("#notes-list"),
    template: document.querySelector("#note-item-template"),
    noResults: document.querySelector("#no-results"),
    count: document.querySelector("#note-count"),
    search: document.querySelector("#search-input"),
    editor: document.querySelector("#editor"),
    emptyState: document.querySelector("#empty-state"),
    title: document.querySelector("#note-title"),
    body: document.querySelector("#note-body"),
    editedDate: document.querySelector("#edited-date"),
    saveStatus: document.querySelector("#save-status"),
    characterCount: document.querySelector("#character-count"),
    deleteButton: document.querySelector("#delete-button"),
  };

  let notes = loadNotes();
  let activeId = notes[0]?.id ?? null;
  let saveTimer = null;

  function loadNotes() {
    try {
      const stored = JSON.parse(localStorage.getItem(STORAGE_KEY));
      if (!Array.isArray(stored)) return [];

      return stored
        .filter((note) => note && typeof note.id === "string")
        .map((note) => ({
          id: note.id,
          title: typeof note.title === "string" ? note.title : "",
          body: typeof note.body === "string" ? note.body : "",
          updatedAt: Number.isFinite(note.updatedAt) ? note.updatedAt : Date.now(),
        }))
        .sort((a, b) => b.updatedAt - a.updatedAt);
    } catch {
      return [];
    }
  }

  function persistNotes() {
    window.clearTimeout(saveTimer);
    localStorage.setItem(STORAGE_KEY, JSON.stringify(notes));
    elements.saveStatus.textContent = "保存済み";
  }

  function scheduleSave() {
    window.clearTimeout(saveTimer);
    elements.saveStatus.textContent = "保存中…";
    saveTimer = window.setTimeout(persistNotes, SAVE_DELAY);
  }

  function createId() {
    if (window.crypto && typeof window.crypto.randomUUID === "function") {
      return window.crypto.randomUUID();
    }
    return `${Date.now()}-${Math.random().toString(16).slice(2)}`;
  }

  function createNote() {
    const note = {
      id: createId(),
      title: "",
      body: "",
      updatedAt: Date.now(),
    };

    notes.unshift(note);
    activeId = note.id;
    elements.search.value = "";
    persistNotes();
    render();
    elements.title.focus();
  }

  function deleteActiveNote() {
    const active = getActiveNote();
    if (!active) return;

    const label = active.title.trim() || "無題のメモ";
    if (!window.confirm(`「${label}」を削除しますか？`)) return;

    notes = notes.filter((note) => note.id !== activeId);
    activeId = notes[0]?.id ?? null;
    persistNotes();
    render();
  }

  function getActiveNote() {
    return notes.find((note) => note.id === activeId) ?? null;
  }

  function updateActiveNote() {
    const active = getActiveNote();
    if (!active) return;

    active.title = elements.title.value;
    active.body = elements.body.value;
    active.updatedAt = Date.now();
    notes.sort((a, b) => b.updatedAt - a.updatedAt);
    updateEditorMeta(active);
    renderList();
    scheduleSave();
  }

  function selectNote(id) {
    persistNotes();
    activeId = id;
    render();
    if (window.matchMedia("(min-width: 761px)").matches) {
      elements.title.focus();
    }
  }

  function getFilteredNotes() {
    const query = elements.search.value.trim().toLocaleLowerCase("ja");
    if (!query) return notes;

    return notes.filter((note) =>
      `${note.title}\n${note.body}`.toLocaleLowerCase("ja").includes(query)
    );
  }

  function getNoteTitle(note) {
    return note.title.trim() || note.body.trim().split(/\r?\n/, 1)[0] || "無題のメモ";
  }

  function getPreview(note) {
    return note.body.replace(/\s+/g, " ").trim() || "本文はまだありません";
  }

  function formatListDate(timestamp) {
    const date = new Date(timestamp);
    const now = new Date();
    const isToday = date.toDateString() === now.toDateString();

    if (isToday) {
      return new Intl.DateTimeFormat("ja-JP", {
        hour: "2-digit",
        minute: "2-digit",
      }).format(date);
    }

    return new Intl.DateTimeFormat("ja-JP", {
      month: "numeric",
      day: "numeric",
    }).format(date);
  }

  function formatEditedDate(timestamp) {
    return `最終編集 ${new Intl.DateTimeFormat("ja-JP", {
      year: "numeric",
      month: "long",
      day: "numeric",
      hour: "2-digit",
      minute: "2-digit",
    }).format(new Date(timestamp))}`;
  }

  function updateEditorMeta(note) {
    elements.editedDate.textContent = formatEditedDate(note.updatedAt);
    elements.characterCount.textContent = `${note.body.length.toLocaleString("ja-JP")}文字`;
  }

  function renderList() {
    const filtered = getFilteredNotes();
    elements.list.replaceChildren();
    elements.count.textContent = `${notes.length}件`;
    elements.noResults.hidden = filtered.length > 0 || notes.length === 0;

    filtered.forEach((note) => {
      const fragment = elements.template.content.cloneNode(true);
      const button = fragment.querySelector(".note-item");
      button.dataset.id = note.id;
      button.classList.toggle("is-active", note.id === activeId);
      button.setAttribute("aria-pressed", String(note.id === activeId));
      fragment.querySelector(".note-item-title").textContent = getNoteTitle(note);
      fragment.querySelector(".note-item-preview").textContent = getPreview(note);
      fragment.querySelector(".note-item-date").textContent = formatListDate(note.updatedAt);
      elements.list.append(fragment);
    });
  }

  function renderEditor() {
    const active = getActiveNote();
    const hasActiveNote = Boolean(active);
    elements.editor.hidden = !hasActiveNote;
    elements.emptyState.hidden = hasActiveNote;
    elements.deleteButton.hidden = !hasActiveNote;

    if (!active) {
      elements.characterCount.textContent = "0文字";
      elements.saveStatus.textContent = "メモはありません";
      return;
    }

    elements.title.value = active.title;
    elements.body.value = active.body;
    elements.saveStatus.textContent = "保存済み";
    updateEditorMeta(active);
  }

  function render() {
    renderList();
    renderEditor();
  }

  document.querySelectorAll("[data-new-note]").forEach((button) => {
    button.addEventListener("click", createNote);
  });

  elements.list.addEventListener("click", (event) => {
    const item = event.target.closest(".note-item");
    if (item?.dataset.id) selectNote(item.dataset.id);
  });

  elements.search.addEventListener("input", renderList);
  elements.title.addEventListener("input", updateActiveNote);
  elements.body.addEventListener("input", updateActiveNote);
  elements.deleteButton.addEventListener("click", deleteActiveNote);

  document.addEventListener("keydown", (event) => {
    const modifier = event.ctrlKey || event.metaKey;

    if (modifier && event.key.toLocaleLowerCase() === "n") {
      event.preventDefault();
      createNote();
    }

    if (modifier && event.key.toLocaleLowerCase() === "s") {
      event.preventDefault();
      persistNotes();
    }

    if (event.key === "Escape" && document.activeElement === elements.search) {
      elements.search.value = "";
      elements.search.blur();
      renderList();
    }
  });

  window.addEventListener("pagehide", persistNotes);
  render();
})();
