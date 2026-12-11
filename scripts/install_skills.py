import argparse, os, shutil
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
def copy_skill(src, dst_root, name):
    dst = os.path.join(dst_root, name)
    if os.path.exists(dst):
        shutil.rmtree(dst)
    shutil.copytree(src, dst)
def main():
    p = argparse.ArgumentParser(description="Install skills from skill-ai sections")
    p.add_argument("--skill", help="Single skill slug to install")
    p.add_argument("--section", help="Entire section folder to install")
    p.add_argument("--target", default=os.path.expanduser("~/.agents/skills"), help="Target skills directory")
    args = p.parse_args()
    os.makedirs(args.target, exist_ok=True)
    sec_root = os.path.join(ROOT, "sections")
    installed = 0
    for sec in sorted(os.listdir(sec_root)):
        sp = os.path.join(sec_root, sec)
        if not os.path.isdir(sp): continue
        if args.section and sec != args.section: continue
        for sk in sorted(os.listdir(sp)):
            skp = os.path.join(sp, sk)
            if not os.path.isdir(skp) or not os.path.isfile(os.path.join(skp, "SKILL.md")): continue
            if args.skill and sk != args.skill: continue
            copy_skill(skp, args.target, sk)
            installed += 1
    print(f"Installed {installed} skill(s) into {args.target}")
if __name__ == "__main__":
    main()
