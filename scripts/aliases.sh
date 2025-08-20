sm() { cd ~/projects/spectromind && source "$(conda info --base)/etc/profile.d/conda.sh" && conda activate spectromind; }
smcode() { sm && code .; }
smjup()  { sm && jupyter lab; }
smpy()   { sm && python "$@"; }
