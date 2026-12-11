import subprocess,sys
for s in ['inventory_sources.py','profile_data.py','normalize_data.py','validate_data.py']:
 subprocess.run([sys.executable,s],check=True)
