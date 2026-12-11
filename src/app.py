"""Notice for users of the retired Streamlit application."""

import streamlit as st


st.set_page_config(
    page_title="Программа переехала · ОА · Поиск",
    page_icon="📚",
    layout="centered",
    initial_sidebar_state="collapsed",
)

st.markdown(
    """
    <style>
      .stApp {
        background:
          radial-gradient(circle at 88% 8%, #c7f3df 0, transparent 34%),
          radial-gradient(circle at 7% 77%, #d8ddff 0, transparent 37%),
          linear-gradient(145deg, #f7f9ff 0%, #e9f3f5 100%);
        color: #192640;
      }
      .block-container { max-width: 850px; padding-top: min(13vh, 108px); }
      .redirect-card {
        padding: clamp(28px, 5vw, 54px);
        border: 1px solid #d8e5e9;
        border-radius: 28px;
        background: #ffffffed;
        box-shadow: 0 26px 75px #253e6b21;
        font-family: "Segoe UI", Arial, sans-serif;
      }
      .redirect-mark {
        width: 70px;
        height: 70px;
        display: grid;
        place-items: center;
        margin-bottom: 26px;
        border-radius: 20px;
        background: linear-gradient(145deg, #5e63ee, #17a790);
        color: white;
        box-shadow: 0 13px 28px #4e78c54b;
      }
      .redirect-eyebrow {
        margin: 0 0 10px;
        color: #5057c5;
        font-size: 13px;
        font-weight: 800;
        letter-spacing: .13em;
        text-transform: uppercase;
      }
      .redirect-card h1 {
        margin: 0 0 15px;
        color: #16223b;
        font-size: clamp(30px, 5vw, 44px);
        line-height: 1.15;
      }
      .redirect-copy {
        margin: 0;
        max-width: 650px;
        color: #586982;
        font-size: 18px;
        line-height: 1.58;
      }
      .redirect-action {
        display: inline-flex;
        align-items: center;
        justify-content: center;
        gap: 12px;
        min-height: 54px;
        margin-top: 30px;
        padding: 0 24px;
        border-radius: 13px;
        background: linear-gradient(110deg, #525fec, #7650d9);
        box-shadow: 0 12px 25px #5d59d638;
        color: #fff !important;
        font-size: 17px;
        font-weight: 750;
        text-decoration: none !important;
      }
      .redirect-action:hover { filter: brightness(1.08); }
      .redirect-action:focus-visible { outline: 3px solid #162d9b; outline-offset: 4px; }
      .redirect-url { margin: 18px 0 0; color: #243b68; font-size: 15px; font-weight: 650; overflow-wrap: anywhere; }
      .redirect-vpn { margin: 9px 0 0; color: #687990; font-size: 14px; }
      .redirect-divider { height: 1px; margin: 28px 0 18px; background: #e2eaf1; }
      .redirect-retired { margin: 0; color: #6b778c; font-size: 14px; line-height: 1.5; }
      @media (max-width: 600px) {
        .block-container { padding-top: 48px; }
        .redirect-copy { font-size: 16px; }
        .redirect-action { display: flex; width: 100%; }
      }
    </style>
    <div class="redirect-card" role="main">
      <div class="redirect-mark" aria-hidden="true">
        <svg width="39" height="39" viewBox="0 0 40 40" fill="none" xmlns="http://www.w3.org/2000/svg">
          <rect x="7" y="8" width="7" height="24" rx="1.5" stroke="currentColor" stroke-width="2.3"/>
          <rect x="17" y="8" width="7" height="24" rx="1.5" stroke="currentColor" stroke-width="2.3"/>
          <path d="M27 9L33 31M26 11L31 9L37 30L32 32" stroke="currentColor" stroke-width="2.3" stroke-linejoin="round"/>
        </svg>
      </div>
      <p class="redirect-eyebrow">Новая версия</p>
      <h1>Программа переехала</h1>
      <p class="redirect-copy">Подбор стандартов по сертификатам теперь работает в программе <strong>«ОА · Поиск»</strong>. Там же можно загрузить макет, найти похожую продукцию и сравнить стандарты.</p>
      <a class="redirect-action" href="https://10.90.9.18:8788/" target="_blank" rel="noopener noreferrer">Открыть новую программу <span aria-hidden="true">↗</span></a>
      <p class="redirect-url">https://10.90.9.18:8788/</p>
      <p class="redirect-vpn">Доступно при подключении к корпоративному VPN.</p>
      <div class="redirect-divider"></div>
      <p class="redirect-retired">Старая версия больше не выполняет поиск и не принимает новые данные.</p>
    </div>
    """,
    unsafe_allow_html=True,
)

# The retired entry point must never continue into the old search or import flows.
st.stop()
