"""Generate a plot of the formula in the proposed estimate, no empirical frequencies."""
from pathlib import Path
import numpy as np
import matplotlib
matplotlib.use('Agg')
from matplotlib import pyplot as plt
from matplotlib.ticker import FuncFormatter
ink='#183247'; teal='#02746e'; secondary='#53687a'; orange='#be5b23'
plt.rcParams.update({'font.size':11,'font.family':'DejaVu Sans','text.color':ink,'axes.labelcolor':ink,'ytick.color':secondary,'xtick.color':secondary})
fig=plt.figure(figsize=(11.3,5.35),facecolor='#ffffff')
fig.text(.06,.914,'Nine observations   /   Height of a competing explanation',fontsize=18,weight='bold')
fig.text(.06,.852,r'Proposed decay exponent $\delta$ in the exceptional proportion $O_\varepsilon(B^{-\delta+\varepsilon})$ for integer inputs, $h=1$.',fontsize=12,color=secondary)
for i,(D,title) in enumerate(((49,'Shift in the degree-49 pencil'),(278,'Predicted tenth observation'))):
    ax=fig.add_axes([.078+i*.49,.22,.38,.47])
    cutoff=D/9; shoulder=D/36
    L=np.linspace(0,cutoff,1500);delta=np.minimum(0.5,1-3*np.sqrt(L/D))
    ax.set_title(title,loc='left',fontsize=12.7,pad=14,fontweight='bold')
    ax.fill_between(L,0,delta,color=teal,alpha=.095)
    ax.plot(L,delta,color=teal,lw=2.7)
    ax.scatter([cutoff],[0],facecolors='white',edgecolors=teal,s=52,linewidths=2,zorder=4)
    ax.axvline(shoulder,color=secondary,lw=1,ls=':')
    if i==0:
        ax.axvline(24/49,color=orange,lw=1.6,ls='--')
        ax.annotate('Earlier cutoff  24/49',(.49,.20),(1.28,.13),color=orange,fontsize=10,arrowprops={'arrowstyle':'->','color':orange})
    ax.text(cutoff*.95,.405,fr'$L<{D}/9$',ha='right',fontsize=14,color=teal)
    ax.set_xticks([0,shoulder,cutoff*.5,cutoff*.75,cutoff])
    ax.xaxis.set_major_formatter(FuncFormatter(lambda n,_:f'{n:.2f}'.rstrip('0').rstrip('.')))
    ax.set_xlim(-.02*cutoff,cutoff*1.04);ax.set_ylim(-.016,.57)
    for side in ('top','right'):ax.spines[side].set_visible(False)
    for side in ('bottom','left'):ax.spines[side].set_color('#abbcc3')
    ax.set_xlabel(r'Height exponent $L$ in $H\leq B^L$',labelpad=5)
    if i==0:ax.set_ylabel(r'Power saving $\delta$',labelpad=4)
    ax.set_axisbelow(True);ax.grid(axis='y',color='#e2ebeb')
fig.text(.06,.045,'The two panels bound different quantities. Open endpoints give no decay guarantee. The curves represent theoretical bounds.',fontsize=10,color=secondary)
plt.savefig(Path(__file__).with_name('nine-term-heights.png'),dpi=165)
