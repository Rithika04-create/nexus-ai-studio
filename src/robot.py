import streamlit as st

def render_robot(message="Ready to help!", mood="Curious"):
    st.markdown(f"""
    <div class="nexus-card" style="text-align:center;min-height:235px">
      <div class="nexus-robot">
        <div class="bot">
          <div class="bot-ear left"></div><div class="bot-ear right"></div>
          <div class="bot-head"><div class="bot-face"><span class="bot-eye"></span><span class="bot-eye"></span><span class="bot-smile"></span></div></div>
          <div class="bot-arm left"></div><div class="bot-arm right"></div>
          <div class="bot-body"></div><div class="bot-core"></div><div class="bot-shadow"></div>
        </div>
      </div>
      <div style="color:#55F7A5;font-weight:800;letter-spacing:.13em">NEXI · {mood.upper()}</div>
      <div style="color:#E8DDF8;margin-top:6px">{message}</div>
    </div>""",unsafe_allow_html=True)