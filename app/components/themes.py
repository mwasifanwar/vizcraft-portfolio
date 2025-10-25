import plotly.express as px

def fig_defaults(fig):
    fig.update_layout(
        margin=dict(l=40,r=20,t=50,b=40),
        template="plotly_dark",
        paper_bgcolor="rgba(0,0,0,0)",
        plot_bgcolor="rgba(0,0,0,0)",
        font=dict(size=13)
    )
    return fig
