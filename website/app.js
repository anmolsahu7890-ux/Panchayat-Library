// Gram Pustakalaya — Interactive Application, 3D Stack Room Engine & 12-Language Indian i18n
(function () {
  const STORAGE_KEY = "gram_pustakalaya_state_v1";
  const LANG_KEY = "gram_pustakalaya_lang_v1";
  const seed = window.LIBRARY_INITIAL_DATA;
  const i18n = window.LIBRARY_I18N;

  const ROOM_COLORS = {
    catalog: "#1b4332",
    membership: "#ad4a3b",
    digital: "#75496e",
    donate: "#b86835",
    programs: "#3d6184"
  };

  const BOOK_LANGUAGES = [
    "English",
    "Hindi",
    "Kannada",
    "Tamil",
    "Telugu",
    "Malayalam",
    "Marathi",
    "Bengali",
    "Gujarati",
    "Punjabi",
    "Odia",
    "Urdu"
  ];

  function loadState() {
    try {
      const saved = localStorage.getItem(STORAGE_KEY);
      if (saved) return JSON.parse(saved);
    } catch (err) {
      console.warn("Could not load saved state, using defaults.", err);
    }
    return {
      books: JSON.parse(JSON.stringify(seed.books)),
      members: JSON.parse(JSON.stringify(seed.initialMembers)),
      donations: JSON.parse(JSON.stringify(seed.initialDonations)),
      issued: JSON.parse(JSON.stringify(seed.initialIssued)),
      rsvpedEvents: []
    };
  }

  let state = loadState();
  let activeCategory = "All";
  let activeRoom = null;
  let currentLang = (() => {
    try {
      const savedLang = localStorage.getItem(LANG_KEY);
      if (savedLang && i18n.translations[savedLang]) return savedLang;
    } catch (_) {}
    return "en";
  })();

  function t(key, vars) {
    const dict = i18n.translations[currentLang] || i18n.translations.en;
    let str = dict[key] || i18n.translations.en[key] || key;
    if (vars) {
      Object.entries(vars).forEach(([k, v]) => {
        str = str.replace(new RegExp(`\\{${k}\\}`, "g"), String(v));
      });
    }
    return str;
  }

  function saveState() {
    try {
      localStorage.setItem(STORAGE_KEY, JSON.stringify(state));
    } catch (err) {
      console.warn("Could not persist state.", err);
    }
  }

  function showToast(msg) {
    const toast = document.getElementById("toast");
    toast.textContent = msg;
    toast.classList.add("show");
    clearTimeout(showToast._timer);
    showToast._timer = setTimeout(() => toast.classList.remove("show"), 3200);
  }

  function openModal(id) {
    document.getElementById(id).classList.add("open");
  }

  function closeModal(id) {
    document.getElementById(id).classList.remove("open");
  }

  function escapeHtml(str) {
    return String(str)
      .replace(/&/g, "&amp;")
      .replace(/</g, "&lt;")
      .replace(/>/g, "&gt;")
      .replace(/"/g, "&quot;")
      .replace(/'/g, "&#39;");
  }

  // =========================================================
  // MULTILINGUAL TRANSLATION MENU & APPLICATION
  // =========================================================
  function populateLanguageSelectors() {
    const homeSel = document.getElementById("homeLangSelect");
    const roomSel = document.getElementById("roomLangSelect");
    const optionsHtml = i18n.languages
      .map((l) => `<option value="${l.code}">${l.native}${l.code !== "en" ? ` (${l.english})` : ""}</option>`)
      .join("");
    homeSel.innerHTML = optionsHtml;
    roomSel.innerHTML = optionsHtml;
    homeSel.value = currentLang;
    roomSel.value = currentLang;

    // Populate catalog filter & member/add-book language dropdowns with all major Indian languages
    const langFilter = document.getElementById("languageFilter");
    const prevFilterVal = langFilter.value || "All";
    langFilter.innerHTML =
      `<option value="All">${escapeHtml(t("allLanguages"))}</option>` +
      BOOK_LANGUAGES.map((l) => `<option value="${l}">${l}</option>`).join("");
    langFilter.value = prevFilterVal;

    const memberLang = document.getElementById("memberLang");
    if (!memberLang.options.length) {
      memberLang.innerHTML = BOOK_LANGUAGES.map((l) => `<option value="${l}">${l}</option>`).join("");
      memberLang.value = "Kannada";
    }

    const newBookLang = document.getElementById("newBookLang");
    if (!newBookLang.options.length) {
      newBookLang.innerHTML = BOOK_LANGUAGES.map((l) => `<option value="${l}">${l}</option>`).join("");
      newBookLang.value = "English";
    }
  }

  function setLanguage(langCode) {
    if (!i18n.translations[langCode]) return;
    currentLang = langCode;
    try {
      localStorage.setItem(LANG_KEY, langCode);
    } catch (_) {}

    const langMeta = i18n.languages.find((l) => l.code === langCode) || i18n.languages[0];
    document.documentElement.lang = langCode;
    document.documentElement.setAttribute("data-script", langMeta.script);

    // Apply RTL only to text-reading rooms/tagline while keeping 3D isometric box scene LTR
    document.getElementById("roomContainer").setAttribute("dir", langMeta.dir);
    document.querySelector(".brand-tagline").setAttribute("dir", langMeta.dir);

    document.getElementById("homeLangSelect").value = langCode;
    document.getElementById("roomLangSelect").value = langCode;
    document.title = t("pageTitle");

    // Translate [data-i18n] elements
    document.querySelectorAll("[data-i18n]").forEach((el) => {
      const key = el.getAttribute("data-i18n");
      el.textContent = t(key);
    });

    // Translate placeholders
    document.querySelectorAll("[data-i18n-placeholder]").forEach((el) => {
      const key = el.getAttribute("data-i18n-placeholder");
      el.setAttribute("placeholder", t(key));
    });

    // Translate SVG 3D Spine Titles & Pills
    document.getElementById("vol0PillText").textContent = t("vol0Pill");
    document.getElementById("vol0TitleText").textContent = t("vol0Title");
    document.getElementById("vol1PillText").textContent = t("vol1Pill");
    document.getElementById("vol1TitleText").textContent = t("vol1Title");
    document.getElementById("vol2PillText").textContent = t("vol2Pill");
    document.getElementById("vol2TitleText").textContent = t("vol2Title");
    document.getElementById("vol3PillText").textContent = t("vol3Pill");
    document.getElementById("vol3TitleText").textContent = t("vol3Title");
    document.getElementById("vol4PillText").textContent = t("vol4Pill");
    document.getElementById("vol4TitleText").textContent = t("vol4Title");

    // Translate fallback list buttons
    document.getElementById("fallbackBtnCatalog").textContent = t("vol0Title");
    document.getElementById("fallbackBtnMembership").textContent = t("vol1Title");
    document.getElementById("fallbackBtnDigital").textContent = t("vol2Title");
    document.getElementById("fallbackBtnDonate").textContent = t("vol3Title");
    document.getElementById("fallbackBtnPrograms").textContent = t("vol4Title");

    // Refresh language filter label & all dynamic views
    const langFilter = document.getElementById("languageFilter");
    if (langFilter.options[0]) langFilter.options[0].textContent = t("allLanguages");

    renderAll();
  }

  // =========================================================
  // COLOR-FLOOD & ROOM NAVIGATION (madhurvirli.com pattern)
  // =========================================================
  const floodEl = document.getElementById("floodLayer");
  const roomShell = document.getElementById("roomShell");

  function openRoom(roomName, sourceEl) {
    const color = ROOM_COLORS[roomName] || "#1b4332";
    activeRoom = roomName;

    if (sourceEl) {
      const rect = sourceEl.getBoundingClientRect();
      const cx = Math.round(((rect.left + rect.width / 2) / window.innerWidth) * 100);
      const cy = Math.round(((rect.top + rect.height / 2) / window.innerHeight) * 100);
      floodEl.style.clipPath = `circle(0% at ${cx}% ${cy}%)`;
      floodEl.style.setProperty("--flood-color", color);
      requestAnimationFrame(() => {
        floodEl.style.clipPath = `circle(155% at ${cx}% ${cy}%)`;
      });
    } else {
      floodEl.style.setProperty("--flood-color", color);
      floodEl.classList.add("active");
    }

    roomShell.style.setProperty("--room-bg", color);
    switchRoomPanel(roomName);

    setTimeout(() => {
      roomShell.classList.add("open");
      roomShell.setAttribute("aria-hidden", "false");
    }, 180);
  }

  function switchRoomPanel(roomName) {
    activeRoom = roomName;
    roomShell.style.setProperty("--room-bg", ROOM_COLORS[roomName] || "#1b4332");
    document.querySelectorAll(".room-panel").forEach((p) => {
      p.classList.toggle("active", p.id === `room-${roomName}`);
    });
    document.querySelectorAll("[data-switch-room]").forEach((tab) => {
      tab.classList.toggle("active", tab.getAttribute("data-switch-room") === roomName);
    });
    roomShell.scrollTop = 0;
  }

  function closeRoom() {
    roomShell.classList.remove("open");
    roomShell.setAttribute("aria-hidden", "true");
    floodEl.classList.remove("active");
    floodEl.style.clipPath = "circle(0% at 50% 50%)";
    activeRoom = null;
  }

  document.querySelectorAll(".volume[data-room]").forEach((vol) => {
    let startX = 0;
    let dragging = false;

    vol.addEventListener("pointerdown", (e) => {
      startX = e.clientX;
      dragging = false;
      const onMove = (ev) => {
        const dx = ev.clientX - startX;
        if (Math.abs(dx) > 6) {
          dragging = true;
          const clamped = Math.max(-28, Math.min(28, dx * 0.25));
          vol.style.setProperty("--spin", `${clamped}deg`);
        }
      };
      const onUp = () => {
        window.removeEventListener("pointermove", onMove);
        window.removeEventListener("pointerup", onUp);
        vol.style.setProperty("--spin", "0deg");
        if (!dragging) {
          openRoom(vol.getAttribute("data-room"), vol);
        }
      };
      window.addEventListener("pointermove", onMove);
      window.addEventListener("pointerup", onUp);
    });

    vol.addEventListener("keydown", (e) => {
      if (e.key === "Enter" || e.key === " ") {
        e.preventDefault();
        openRoom(vol.getAttribute("data-room"), vol);
      }
    });
  });

  document.querySelectorAll("[data-room-trigger]").forEach((btn) => {
    btn.addEventListener("click", () => openRoom(btn.getAttribute("data-room-trigger"), btn));
  });

  document.querySelectorAll("[data-switch-room]").forEach((tab) => {
    tab.addEventListener("click", () => switchRoomPanel(tab.getAttribute("data-switch-room")));
  });

  document.getElementById("closeRoomBtn").addEventListener("click", closeRoom);
  document.addEventListener("keydown", (e) => {
    if (e.key === "Escape" && activeRoom) closeRoom();
  });

  // =========================================================
  // LIBRARY STATE & INTERACTIVE ROOM RENDERING
  // =========================================================
  function renderStats() {
    const totalCopies = state.books.reduce((sum, b) => sum + b.copiesTotal, 0);
    const availableCopies = state.books.reduce((sum, b) => sum + b.copiesAvailable, 0);
    const donatedCount = state.donations.reduce((sum, d) => sum + Number(d.quantity || 0), 0);

    document.getElementById("statTotalBooks").textContent = totalCopies;
    document.getElementById("statAvailableBooks").textContent = availableCopies;
    document.getElementById("statMembers").textContent = state.members.length;
    document.getElementById("statDonations").textContent = donatedCount;

    const issuedLabel = t("issuedBtn", { count: state.issued.length });
    document.getElementById("homeIssuedLabel").textContent = issuedLabel;
    document.getElementById("roomIssuedLabel").textContent = issuedLabel;

    document.getElementById("cornerLiveSummary").textContent = t("summaryFmt", {
      books: totalCopies,
      members: state.members.length
    });
  }

  function renderCategoryPills() {
    const categories = ["All", ...new Set(state.books.map((b) => b.category))];
    const container = document.getElementById("categoryPills");
    container.innerHTML = "";
    categories.forEach((cat) => {
      const btn = document.createElement("button");
      btn.type = "button";
      btn.className = "cat-btn" + (cat === activeCategory ? " active" : "");
      btn.textContent = cat === "All" ? t("catAll") : cat;
      btn.addEventListener("click", () => {
        activeCategory = cat;
        renderCategoryPills();
        renderBooks();
      });
      container.appendChild(btn);
    });
  }

  function renderBooks() {
    const query = document.getElementById("searchInput").value.trim().toLowerCase();
    const lang = document.getElementById("languageFilter").value;
    const avail = document.getElementById("availabilityFilter").value;
    const grid = document.getElementById("booksGrid");

    const filtered = state.books.filter((book) => {
      const matchesCat = activeCategory === "All" || book.category === activeCategory;
      const matchesLang = lang === "All" || book.language === lang;
      const matchesAvail = avail === "All" || book.copiesAvailable > 0;
      const matchesQuery =
        !query ||
        book.title.toLowerCase().includes(query) ||
        book.author.toLowerCase().includes(query) ||
        book.category.toLowerCase().includes(query) ||
        book.summary.toLowerCase().includes(query);
      return matchesCat && matchesLang && matchesAvail && matchesQuery;
    });

    if (filtered.length === 0) {
      grid.innerHTML = `
        <div class="paper-card" style="grid-column: 1 / -1; text-align: center;">
          <h3>${escapeHtml(t("lblNoBooks"))}</h3>
          <p>${escapeHtml(t("lblNoBooksDesc"))}</p>
        </div>`;
      return;
    }

    grid.innerHTML = "";
    filtered.forEach((book) => {
      const card = document.createElement("article");
      card.className = "book-card";
      const isAvail = book.copiesAvailable > 0;
      card.innerHTML = `
        <div>
          <div class="book-meta-top">
            <span class="badge badge-cat">${escapeHtml(book.category)}</span>
            <span class="badge ${isAvail ? "badge-avail" : "badge-out"}">
              ${isAvail ? escapeHtml(t("lblAvailableOf", { avail: book.copiesAvailable, total: book.copiesTotal })) : escapeHtml(t("lblAllIssued"))}
            </span>
          </div>
          <h3 class="book-title">${escapeHtml(book.title)}</h3>
          <div class="book-author">${escapeHtml(book.author)} &bull; ${escapeHtml(book.language)}</div>
          <p class="book-summary">${escapeHtml(book.summary)}</p>
        </div>
        <div class="book-footer">
          <span>${escapeHtml(book.shelf)} &bull; ${escapeHtml(book.id)}</span>
          <button type="button" class="btn btn-sm ${isAvail ? "btn-dark" : "btn-outline-dark"}" ${isAvail ? "" : "disabled"} data-issue="${escapeHtml(book.id)}">
            ${escapeHtml(isAvail ? t("btnIssueBook") : t("btnUnavailable"))}
          </button>
        </div>
      `;
      const btn = card.querySelector("[data-issue]");
      if (isAvail) btn.addEventListener("click", () => startIssueModal(book.id));
      grid.appendChild(card);
    });
  }

  function startIssueModal(bookId) {
    const book = state.books.find((b) => b.id === bookId);
    if (!book || book.copiesAvailable <= 0) return;

    document.getElementById("issueBookId").value = book.id;
    document.getElementById("issueBookTitle").textContent = `${book.title} (${book.copiesAvailable} available)`;

    const latestMember = state.members[state.members.length - 1];
    if (latestMember) {
      document.getElementById("borrowerName").value = latestMember.name;
      document.getElementById("borrowerId").value = latestMember.memberId;
    }

    const due = new Date();
    due.setDate(due.getDate() + 14);
    document.getElementById("dueDate").value = due.toISOString().split("T")[0];
    openModal("issueModal");
  }

  function renderDigitalHub() {
    const grid = document.getElementById("digitalGrid");
    grid.innerHTML = "";
    seed.digitalResources.forEach((res) => {
      const card = document.createElement("div");
      card.className = "paper-card";
      card.innerHTML = `
        <span class="badge badge-cat" style="margin-bottom: 0.5rem;">${escapeHtml(res.tag)}</span>
        <h3>${escapeHtml(res.title)}</h3>
        <p>${escapeHtml(res.description)}</p>
        <div class="resource-meta">
          <span><strong>${escapeHtml(res.audience)}</strong></span>
          <button type="button" class="btn btn-outline-dark btn-sm" data-guide="${escapeHtml(res.id)}">${escapeHtml(t("btnGuide"))}</button>
        </div>
      `;
      card.querySelector("[data-guide]").addEventListener("click", () => {
        document.getElementById("infoModalTitle").textContent = res.guideTitle;
        document.getElementById("infoModalBody").innerHTML = `
          <p style="color: #555e59; margin-bottom: 0.85rem;">
            <strong>${escapeHtml(res.mode)}</strong> &nbsp;|&nbsp; ${escapeHtml(res.audience)}
          </p>
          <ul style="padding-left: 1.2rem; display: grid; gap: 0.5rem; font-size: 0.93rem;">
            ${res.guidePoints.map((pt) => `<li>${escapeHtml(pt)}</li>`).join("")}
          </ul>
        `;
        openModal("infoModal");
      });
      grid.appendChild(card);
    });
  }

  function renderDonations() {
    const feed = document.getElementById("donationsFeed");
    feed.innerHTML = "";
    state.donations.slice(0, 6).forEach((don) => {
      const item = document.createElement("div");
      item.className = "feed-item";
      item.innerHTML = `
        <div>
          <strong>${escapeHtml(don.bookTitle)}</strong>
          <div style="font-size: 0.8rem; color: #555e59;">
            ${escapeHtml(don.donor)} &bull; ${escapeHtml(don.category)} (${escapeHtml(don.condition)})
          </div>
        </div>
        <span class="badge badge-avail">+${Number(don.quantity)}</span>
      `;
      feed.appendChild(item);
    });
  }

  function renderEvents() {
    const list = document.getElementById("eventsList");
    list.innerHTML = "";
    seed.events.forEach((ev) => {
      const joined = state.rsvpedEvents.includes(ev.id);
      const count = ev.rsvps + (joined ? 1 : 0);
      const item = document.createElement("div");
      item.className = "paper-card";
      item.innerHTML = `
        <span class="badge badge-cat">${escapeHtml(ev.day)} &bull; ${escapeHtml(ev.time)}</span>
        <h3 style="margin-top: 0.45rem;">${escapeHtml(ev.title)}</h3>
        <p style="font-size: 0.86rem;">
          <strong>${escapeHtml(ev.host)}</strong> &bull; ${escapeHtml(ev.location)}
        </p>
        <div class="resource-meta">
          <span>${escapeHtml(t("lblAttending", { count }))}</span>
          <button type="button" class="btn btn-sm ${joined ? "btn-accent" : "btn-outline-dark"}" data-rsvp="${escapeHtml(ev.id)}">
            ${escapeHtml(joined ? t("btnRegistered") : t("btnJoinProgram"))}
          </button>
        </div>
      `;
      item.querySelector("[data-rsvp]").addEventListener("click", () => {
        if (joined) {
          state.rsvpedEvents = state.rsvpedEvents.filter((id) => id !== ev.id);
          showToast("Removed RSVP for " + ev.title);
        } else {
          state.rsvpedEvents.push(ev.id);
          showToast("Registered for " + ev.title);
        }
        saveState();
        renderEvents();
      });
      list.appendChild(item);
    });
  }

  function renderIssuedList() {
    const list = document.getElementById("issuedList");
    if (state.issued.length === 0) {
      list.innerHTML = `<p style="color: #555e59;">${escapeHtml(t("lblNoIssued"))}</p>`;
      return;
    }
    list.innerHTML = "";
    state.issued.forEach((tx) => {
      const item = document.createElement("div");
      item.className = "feed-item";
      item.innerHTML = `
        <div>
          <strong>${escapeHtml(tx.bookTitle)}</strong>
          <div style="font-size: 0.8rem; color: #555e59;">
            ${escapeHtml(tx.borrowerName)} (${escapeHtml(tx.memberId)}) &bull; ${escapeHtml(tx.dueDate)}
          </div>
        </div>
        <button type="button" class="btn btn-outline-dark btn-sm" data-return="${escapeHtml(tx.txId)}">${escapeHtml(t("btnReturn"))}</button>
      `;
      item.querySelector("[data-return]").addEventListener("click", () => {
        const book = state.books.find((b) => b.id === tx.bookId);
        if (book && book.copiesAvailable < book.copiesTotal) {
          book.copiesAvailable += 1;
        }
        state.issued = state.issued.filter((itemTx) => itemTx.txId !== tx.txId);
        saveState();
        renderStats();
        renderBooks();
        renderIssuedList();
        showToast(`Returned "${tx.bookTitle}" to shelf.`);
      });
      list.appendChild(item);
    });
  }

  function renderTeam() {
    const grid = document.getElementById("teamGrid");
    grid.innerHTML = "";
    seed.team.forEach((member) => {
      const card = document.createElement("div");
      card.className = "team-card";
      card.innerHTML = `
        <h3 style="margin-bottom:0.1rem;">${escapeHtml(member.name)}</h3>
        <span class="team-usn">${escapeHtml(member.usn)}</span>
        <div style="font-weight: 600; font-size: 0.87rem; color: #1b4332; margin-bottom: 0.3rem;">
          ${escapeHtml(member.role)}
        </div>
        <p style="font-size: 0.84rem; color: #555e59;">${escapeHtml(member.focus)}</p>
      `;
      grid.appendChild(card);
    });
  }

  function updateCardPreview(member) {
    if (!member) return;
    document.getElementById("cardMemberId").textContent = member.memberId;
    document.getElementById("cardMemberName").textContent = member.name;
    document.getElementById("cardMemberWard").textContent = member.ward;
    document.getElementById("cardMemberGroup").textContent = member.group;
    document.getElementById("cardMemberLang").textContent = member.language;
  }

  // Language switcher listeners
  document.getElementById("homeLangSelect").addEventListener("change", (e) => {
    setLanguage(e.target.value);
    const meta = i18n.languages.find((l) => l.code === e.target.value);
    if (meta) showToast(`Language: ${meta.native} (${meta.english})`);
  });

  document.getElementById("roomLangSelect").addEventListener("change", (e) => {
    setLanguage(e.target.value);
    const meta = i18n.languages.find((l) => l.code === e.target.value);
    if (meta) showToast(`Language: ${meta.native} (${meta.english})`);
  });

  // Filters & Forms
  document.getElementById("searchInput").addEventListener("input", renderBooks);
  document.getElementById("languageFilter").addEventListener("change", renderBooks);
  document.getElementById("availabilityFilter").addEventListener("change", renderBooks);
  document.getElementById("clearFiltersBtn").addEventListener("click", () => {
    activeCategory = "All";
    document.getElementById("searchInput").value = "";
    document.getElementById("languageFilter").value = "All";
    document.getElementById("availabilityFilter").value = "All";
    renderCategoryPills();
    renderBooks();
  });

  document.getElementById("memberForm").addEventListener("submit", (e) => {
    e.preventDefault();
    const nextNum = 101 + state.members.length;
    const newMember = {
      memberId: `GP-2026-${nextNum}`,
      name: document.getElementById("memberName").value.trim(),
      ward: document.getElementById("memberWard").value.trim(),
      group: document.getElementById("memberGroup").value,
      language: document.getElementById("memberLang").value,
      joined: new Date().toISOString().split("T")[0]
    };
    state.members.push(newMember);
    saveState();
    updateCardPreview(newMember);
    renderStats();
    e.target.reset();
    showToast(`Welcome ${newMember.name}! Card ${newMember.memberId} generated.`);
  });

  document.getElementById("donateForm").addEventListener("submit", (e) => {
    e.preventDefault();
    const qty = Math.max(1, parseInt(document.getElementById("donateQty").value, 10) || 1);
    const title = document.getElementById("donateTitle").value.trim();
    const category = document.getElementById("donateCat").value;
    const donor = document.getElementById("donorName").value.trim();
    const condition = document.getElementById("donateCond").value;

    state.donations.unshift({
      id: "DON-" + Date.now(),
      donor,
      bookTitle: title,
      category,
      quantity: qty,
      condition,
      date: new Date().toISOString().split("T")[0]
    });

    state.books.unshift({
      id: "BK-" + (101 + state.books.length),
      title,
      author: `Donated by ${donor}`,
      category,
      language: "English",
      shelf: "Community Shelf",
      copiesTotal: qty,
      copiesAvailable: qty,
      year: 2026,
      summary: `Community-donated (${condition}) addition to Gram Pustakalaya.`
    });

    saveState();
    renderStats();
    renderDonations();
    renderCategoryPills();
    renderBooks();
    e.target.reset();
    document.getElementById("donateQty").value = 5;
    showToast(`Thank you ${donor}! ${qty} books added to the library.`);
  });

  document.getElementById("issueForm").addEventListener("submit", (e) => {
    e.preventDefault();
    const bookId = document.getElementById("issueBookId").value;
    const book = state.books.find((b) => b.id === bookId);
    if (!book || book.copiesAvailable <= 0) return;

    book.copiesAvailable -= 1;
    state.issued.unshift({
      txId: "TX-" + Date.now().toString().slice(-4),
      bookId: book.id,
      bookTitle: book.title,
      borrowerName: document.getElementById("borrowerName").value.trim(),
      memberId: document.getElementById("borrowerId").value.trim(),
      issueDate: new Date().toISOString().split("T")[0],
      dueDate: document.getElementById("dueDate").value
    });

    saveState();
    closeModal("issueModal");
    renderStats();
    renderBooks();
    showToast(`Issued "${book.title}" successfully!`);
  });

  document.getElementById("addBookForm").addEventListener("submit", (e) => {
    e.preventDefault();
    const copies = Math.max(1, parseInt(document.getElementById("newBookCopies").value, 10) || 1);
    const newBook = {
      id: "BK-" + (101 + state.books.length),
      title: document.getElementById("newBookTitle").value.trim(),
      author: document.getElementById("newBookAuthor").value.trim(),
      category: document.getElementById("newBookCat").value,
      language: document.getElementById("newBookLang").value,
      shelf: "New Arrivals",
      copiesTotal: copies,
      copiesAvailable: copies,
      year: 2026,
      summary: document.getElementById("newBookSummary").value.trim() || "Newly cataloged Panchayat library title."
    };
    state.books.unshift(newBook);
    saveState();
    closeModal("addBookModal");
    e.target.reset();
    renderStats();
    renderCategoryPills();
    renderBooks();
    showToast(`Added "${newBook.title}" to catalog.`);
  });

  const openIssuedModal = () => {
    renderIssuedList();
    openModal("issuedModal");
  };
  document.getElementById("openIssuedBtn").addEventListener("click", openIssuedModal);
  document.getElementById("roomIssuedBtn").addEventListener("click", openIssuedModal);
  document.getElementById("addBookModalBtn").addEventListener("click", () => openModal("addBookModal"));

  document.getElementById("openDashboardBtn").addEventListener("click", () => {
    const byCat = {};
    state.books.forEach((b) => {
      byCat[b.category] = (byCat[b.category] || 0) + b.copiesTotal;
    });
    const rows = Object.entries(byCat)
      .map(
        ([cat, count]) => `
        <div style="display:flex; justify-content:space-between; padding:0.45rem 0; border-bottom:1px solid #dfd3c0;">
          <span>${escapeHtml(cat)}</span>
          <strong>${count}</strong>
        </div>`
      )
      .join("");
    document.getElementById("infoModalTitle").textContent = t("btnSnapshot");
    document.getElementById("infoModalBody").innerHTML = `
      <div style="margin-bottom: 1rem;">${rows}</div>
      <div style="background: #e6f0eb; padding: 0.85rem; border-radius: 10px; font-size: 0.9rem;">
        <strong>${escapeHtml(t("issuedBtn", { count: state.issued.length }))}</strong> &bull; ${escapeHtml(t("summaryFmt", { books: state.books.reduce((s, b) => s + b.copiesTotal, 0), members: state.members.length }))}
      </div>
    `;
    openModal("infoModal");
  });

  document.getElementById("resetDemoBtn").addEventListener("click", () => {
    localStorage.removeItem(STORAGE_KEY);
    state = loadState();
    activeCategory = "All";
    renderAll();
    showToast("Demo library data restored to initial state.");
  });

  document.querySelectorAll("[data-close]").forEach((btn) => {
    btn.addEventListener("click", () => closeModal(btn.getAttribute("data-close")));
  });

  document.querySelectorAll(".modal-backdrop").forEach((backdrop) => {
    backdrop.addEventListener("click", (e) => {
      if (e.target === backdrop) backdrop.classList.remove("open");
    });
  });

  function renderAll() {
    renderStats();
    renderCategoryPills();
    renderBooks();
    renderDigitalHub();
    renderDonations();
    renderEvents();
    renderTeam();
    updateCardPreview(state.members[state.members.length - 1]);
  }

  populateLanguageSelectors();
  setLanguage(currentLang);
})();
