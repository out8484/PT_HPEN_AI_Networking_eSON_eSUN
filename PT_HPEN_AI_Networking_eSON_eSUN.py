"""
PT_HPEN_AI_Networking_eSON_eSUN · Interactive Web Presentation Portal (Streamlit)
================================================================================
[HPEN] AI 네트워킹의 미래! 그리고, 워크로드에서 쿨링까지, eSON & eSUN (Discover v2.6)
"""

import inspect
import json
from pathlib import Path
import streamlit as st
import streamlit.components.v1 as components

BASE_DIR = Path(__file__).resolve().parent
PAGES_BASE_URL = "https://out8484.github.io/PT_HPEN_AI_Networking_eSON_eSUN/"

st.set_page_config(
    page_title="[HPEN] AI 네트워킹의 미래 · eSON & eSUN",
    page_icon="🟢",
    layout="wide",
    initial_sidebar_state="collapsed",
)

st.markdown(
    """
    <style>
      .block-container {
        padding-top: 2.4rem;
        padding-bottom: 1rem;
        padding-left: 1.5rem;
        padding-right: 1.5rem;
        max-width: 100%;
      }
      header[data-testid="stHeader"] {
        background: rgba(5, 8, 15, 0.85);
      }
      .hpe-badge {
        display: inline-block;
        padding: 3px 10px;
        border-radius: 999px;
        font-size: 12px;
        font-weight: 700;
        background: rgba(1, 169, 130, 0.16);
        color: #5eead4;
        border: 1px solid rgba(1, 169, 130, 0.5);
      }
      .note-card {
        background: #0e1525;
        border: 1px solid #25344f;
        border-radius: 10px;
        padding: 16px 18px;
        font-size: 15px;
        line-height: 1.75;
        color: #f1f5f9;
        white-space: pre-wrap;
      }
    </style>
    """,
    unsafe_allow_html=True,
)


@st.cache_data
def load_slides():
    data_path = BASE_DIR / "assets" / "slides_data.json"
    if data_path.exists():
        return json.loads(data_path.read_text(encoding="utf-8"))
    return []


slides = load_slides()

# Top Header
st.markdown(
    '<div style="display:flex;align-items:center;justify-content:space-between;flex-wrap:wrap;gap:8px;margin-bottom:8px;">'
    '<div style="font-size:19px;font-weight:800;color:#f8fafc;">🟢 [HPEN] AI 네트워킹의 미래! 그리고, 워크로드에서 쿨링까지, eSON &amp; eSUN</div>'
    '<span class="hpe-badge">2026 HPE Discover More Seoul · v2.6 (40 Slides)</span>'
    '</div>',
    unsafe_allow_html=True,
)

view = st.radio(
    "보기 선택",
    [
        "🎬 인터랙티브 슬라이드 발표 (전체 기능)",
        "📝 슬라이드 & 발표자 스크립트 보기",
        "🎥 임베드 동영상 (Slide 10 · 23)",
    ],
    horizontal=True,
    label_visibility="collapsed",
)

if view == "🎬 인터랙티브 슬라이드 발표 (전체 기능)":
    st.caption(
        "💡 단축키: `→`/`Space`(다음) · `←`(이전) · `F`(전체화면) · `N`(발표자 노트) · `P`(듀얼모니터 발표자 창) · `G`(40장 목록) · `/`(검색) · `V`(동영상) · `L`(레이저) · `D`(판서)  |  "
        f"[🔗 독립 전체화면 열기]({PAGES_BASE_URL})"
    )
    index_path = BASE_DIR / "index.html"
    if index_path.exists():
        raw_html = index_path.read_text(encoding="utf-8")
        # Inject <base> so all 40 HD slides and MP4 videos stream cleanly from GitHub Pages CDN inside Streamlit iframe
        embedded_html = raw_html.replace(
            "<head>",
            f'<head>\n  <base href="{PAGES_BASE_URL}" />',
            1,
        )
        components.html(embedded_html, height=820, scrolling=False)
    else:
        st.error("index.html 파일을 찾을 수 없습니다.")

elif view == "📝 슬라이드 & 발표자 스크립트 보기":
    col_search, col_dl = st.columns([3, 1])
    with col_search:
        query = st.text_input(
            "키워드 검색 (슬라이드 제목·본문·발표자 노트)",
            placeholder="예: QFX5250, 1.6T, Cold Plate, ORv3, eSUN, UALoE, 쿨링...",
        )

    full_script_md = "\n\n---\n\n".join(
        f"## Slide {s['index']:02d} — {s['title']}\n\n{s['notes'] or '(발표자 노트 없음)'}"
        for s in slides
    )
    with col_dl:
        st.markdown("<div style='height:28px;'></div>", unsafe_allow_html=True)
        st.download_button(
            "📥 전체 스크립트 다운로드 (.md)",
            data=full_script_md,
            file_name="PT_HPEN_AI_Networking_eSON_eSUN_Script.md",
            mime="text/markdown",
            use_container_width=True,
        )

    filtered = [
        s
        for s in slides
        if not query.strip()
        or query.lower() in s["title"].lower()
        or query.lower() in s["text"].lower()
        or query.lower() in s["notes"].lower()
    ]

    if not filtered:
        st.warning("검색어와 일치하는 슬라이드가 없습니다.")
    else:
        selected = st.selectbox(
            f"슬라이드 선택 ({len(filtered)}장 검색됨)",
            options=filtered,
            format_func=lambda s: f"Slide {s['index']:02d} — {s['title']}" + (" 🎬" if s.get("video") else ""),
        )
        c_img, c_note = st.columns([1.35, 1])
        with c_img:
            img_kwargs = (
                {"use_container_width": True}
                if "use_container_width" in inspect.signature(st.image).parameters
                else {"use_column_width": True}
            )
            img_file = BASE_DIR / selected["image"]
            if img_file.exists():
                st.image(str(img_file), **img_kwargs)
            else:
                st.image(PAGES_BASE_URL + selected["image"], **img_kwargs)
        with c_note:
            st.markdown(f"#### 📝 Slide {selected['index']:02d} 발표자 노트")
            note_txt = selected["notes"] or "(이 슬라이드에 작성된 발표자 노트가 없습니다.)"
            st.markdown(f'<div class="note-card">{note_txt}</div>', unsafe_allow_html=True)

elif view == "🎥 임베드 동영상 (Slide 10 · 23)":
    c1, c2 = st.columns(2)
    with c1:
        st.markdown("#### 🎬 Slide 10 임베드 영상 (`media1.mp4`)")
        v1 = BASE_DIR / "assets" / "media" / "media1.mp4"
        if v1.exists():
            st.video(str(v1))
    with c2:
        st.markdown("#### 🎬 Slide 23 임베드 영상 (`media2.mp4`)")
        v2 = BASE_DIR / "assets" / "media" / "media2.mp4"
        if v2.exists():
            st.video(str(v2))
