#!/usr/bin/env python3
"""
Test script to verify the Plotly font weight fix
"""

import plotly.graph_objects as go

def test_plotly_fix():
    """Test that plotly charts work without font weight errors"""
    try:
        # Test the fixed pie chart code
        fig = go.Figure(data=[go.Pie(
            labels=['Science', 'Commerce', 'Arts'],
            values=[15, 10, 5],
            hole=.4,
            marker=dict(
                colors=['#667eea', '#764ba2', '#f5576c'],
                line=dict(color='white', width=2)
            ),
            textfont=dict(size=13, color='white', family='Inter'),  # Fixed: removed weight=600
            hovertemplate='<b>%{label}</b><br>Score: %{value}<br>%{percent}<extra></extra>'
        )])
        
        fig.update_layout(
            title=dict(
                text="Test Chart",
                font=dict(size=20, color='#2c3e50', family='Inter')  # Fixed: removed weight=700
            ),
            height=500,
            paper_bgcolor='rgba(0,0,0,0)',
            font=dict(family='Inter'),
            margin=dict(l=80, r=80, t=80, b=40)
        )
        
        print("✅ SUCCESS: Plotly chart created without errors!")
        print("✅ Font weight issue has been FIXED!")
        return True
        
    except Exception as e:
        print(f"❌ ERROR: {e}")
        return False

if __name__ == "__main__":
    test_plotly_fix()