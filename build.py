import hashlib,json,pathlib,shutil,sys
root=pathlib.Path(__file__).resolve().parent
out=root/(sys.argv[1] if len(sys.argv)>1 else '_site')
if out.name not in ['_site','preview']: raise SystemExit('Invalid destination')
if out.exists(): shutil.rmtree(out)
shutil.copytree(root/'site',out)
(out/'videos').mkdir(exist_ok=True)
for film in json.loads((root/'manifest.json').read_text()).values():
    target=out/'videos'/film['file']; digest=hashlib.sha256()
    with target.open('wb') as f:
        for part in film['parts']:
            with (root/part).open('rb') as source:
                for block in iter(lambda:source.read(1024*1024),b''):
                    f.write(block); digest.update(block)
    if target.stat().st_size != film['size'] or digest.hexdigest()!=film['sha256']: raise SystemExit('Damaged film: '+film['file'])
    print('OK',film['file'])
(out/'.nojekyll').touch()
