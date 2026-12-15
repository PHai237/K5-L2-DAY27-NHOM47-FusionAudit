"""Import only practice03/04 using the original script and real local CVAT login."""
import argparse
import csv
from datetime import datetime, timezone, timedelta
import getpass
import hashlib
import json
import os
from pathlib import Path
import subprocess
import sys
import zipfile

ROOT=Path(__file__).resolve().parents[1]
OUT=ROOT/'ket-qua'
SEQUENCES=('03','04')
sys.path.insert(0,str(ROOT))
from scripts.push_cvat_labels import build_tracks_payload, _frame_map_from_task  # noqa: E402
from verify_seq01_import import compare_shape, VerificationError  # noqa: E402


def digest(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def now():
    return datetime.now(timezone(timedelta(hours=7))).isoformat(timespec='seconds')


def original_gate(checkpoint):
    result=subprocess.run([sys.executable,'-X','utf8','-m','labkit','--checkpoint',checkpoint],
                          cwd=ROOT,capture_output=True,text=True,encoding='utf-8')
    if result.returncode:
        raise VerificationError(f'Checkpoint {checkpoint} failed; no imports attempted.')


def preflight():
    original_gate('team');original_gate('thresholds')
    if subprocess.run(['git','rev-parse','--verify','--quiet','refs/tags/lock-d27'],cwd=ROOT,capture_output=True).returncode==0:
        raise VerificationError('A lock tag exists; preserve state and review next steps.')
    with (OUT/'cvat_packages.csv').open(encoding='utf-8-sig',newline='') as handle:
        packages={r['seq']:r for r in csv.DictReader(handle)}
    prepared=[]
    from cvat_sdk.api_client.model.tracked_shape import TrackedShape
    for seq in SEQUENCES:
        directory=ROOT/'data'/f'sequence_{seq}'
        labels=directory/'labels.json'
        package=packages[f'sequence_{seq}']
        archive=Path(package['zip_path'])
        if not archive.is_file() or digest(archive)!=package['sha256']:
            raise VerificationError(f'seq{seq}: verified ZIP is missing or has changed.')
        source=json.loads(labels.read_text(encoding='utf-8'))['frames']
        if len(source)!=20 or [fr['frame'] for fr in source]!=list(range(20)):
            raise VerificationError(f'seq{seq}: expected20source frames.')
        with zipfile.ZipFile(archive) as z:
            if len(z.namelist())!=140 or z.testzip() is not None:
                raise VerificationError(f'seq{seq}: ZIP structure/CRC failed.')
        # SDK payload validation is offline. No image contents leave this process.
        tracks=build_tracks_payload(labels,{i:i for i in range(20)},1,1)
        for track in tracks:
            for sh in track['shapes']:
                wrapped=TrackedShape(frame=sh['frame'],type=sh['type'],points=sh['points'],
                                     outside=sh['outside'],occluded=sh['occluded'],attributes=[],keyframe=True,z_order=0)
                compare_shape(sh,wrapped)
        expected_labels=sum(len(fr['objects']) for fr in source)
        prepared.append(dict(sequence=seq,task_name=f'D27-NHOM47-seq{seq}',directory=str(directory),
            labels=str(labels),zip=str(archive),zip_sha256=package['sha256'],source_labels_sha256=digest(labels),
            frames=20,related_camera_files=60,tracks=len(tracks),visible_label_instances=expected_labels,
            tracked_shapes_including_outside_markers=sum(len(t['shapes']) for t in tracks)))
    return prepared


def verify_task(task,item):
    meta=task.get_meta()
    if task.name!=item['task_name'] or task.dimension!='3d' or task.size!=20 or len(meta.frames)!=20:
        raise VerificationError(f"seq{item['sequence']}: task identity/dimension/frame mismatch.")
    if any(frame.related_files!=3 for frame in meta.frames):
        raise VerificationError(f"seq{item['sequence']}: expected3related camera files per frame.")
    cars=[label for label in task.get_labels() if label.name=='Car']
    if len(cars)!=1:
        raise VerificationError('Expected exactly one Car label.')
    car=cars[0]
    attrs=[a for a in car.attributes if a.name=='track_id']
    if len(attrs)!=1:
        raise VerificationError('Expected exactly one track_id attribute.')
    expected=build_tracks_payload(Path(item['labels']),_frame_map_from_task(task),car.id,attrs[0].id)
    ann=task.get_annotations()
    if ann.shapes or ann.tags or len(ann.tracks)!=len(expected):
        raise VerificationError('Unexpected annotation counts; existing annotations were not replaced.')
    actual={}
    for track in ann.tracks:
        keys=[a.value for a in track.attributes if a.spec_id==attrs[0].id]
        if len(keys)!=1 or keys[0] in actual or track.label_id!=car.id:
            raise VerificationError('Unexpected or duplicate source track IDs.')
        actual[keys[0]]=track
    shape_count=0;visible_count=0
    for track in expected:
        key=track['attributes'][0]['value']
        observed=actual.get(key)
        if observed is None or observed.frame!=track['frame']:
            raise VerificationError('Missing track or wrong start frame.')
        wanted=sorted(track['shapes'],key=lambda s:s['frame'])
        found=sorted(observed.shapes,key=lambda s:s.frame)
        if len(wanted)!=len(found):raise VerificationError('Track shape count mismatch.')
        for left,right in zip(wanted,found):
            compare_shape(left,right)
            shape_count+=1;visible_count+=not right.outside
    if visible_count!=item['visible_label_instances']:
        raise VerificationError('Visible cuboid count differs from source labels.')
    jobs=[j.id for j in task.get_jobs()]
    result=dict(recorded_at=now(),task_id=task.id,task_name=task.name,job_ids=jobs,
        task_url=f'http://localhost:8080/tasks/{task.id}',
        job_urls=[f'http://localhost:8080/tasks/{task.id}/jobs/{j}' for j in jobs],
        frames=20,related_camera_files=60,tracks=len(ann.tracks),tracked_shapes=shape_count,
        visible_cuboids=visible_count,source_labels_sha256=item['source_labels_sha256'],
        zip_sha256=item['zip_sha256'],verification='PASS: API metadata and complete original cuboid payload',
        images_requested_by_verifier=0,source_labels_changed=False,original_logic_changed=False,
        human_QC='pending',holdout_accessed=False)
    return result


def main():
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--preflight-only',action='store_true',help='Offline checks only; no credentials or API writes.')
    args=parser.parse_args()
    items=preflight()
    private=ROOT/'local/cvat_remaining_practice_status.json'
    private.parent.mkdir(exist_ok=True)
    state=dict(recorded_at=now(),scope='practice03and04only',preflight=items,verified_tasks=[],
               images_opened=0,holdout_accessed=False,git_operations=False)
    private.write_text(json.dumps(state,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
    if args.preflight_only:
        print(json.dumps(dict(preflight='PASS',sequences=items,API_writes=0),ensure_ascii=False,indent=2))
        return 0
    print('Practice03/04only. Enter your own local CVAT credentials here, never in chat.')
    username=input('CVAT username: ').strip()
    if not username:raise VerificationError('Username required.')
    password=getpass.getpass('CVAT password (hidden): ')
    if not password:raise VerificationError('Password required.')
    from cvat_sdk import make_client
    with make_client('http://localhost:8080',credentials=(username,password)) as client:
        tasks=client.tasks.list()
        for item in items:
            matches=[task for task in tasks if task.name==item['task_name']]
            if len(matches)>1:raise VerificationError('Duplicate task names found; no import attempted.')
        for item in items:
            seq=item['sequence']
            matches=[task for task in client.tasks.list() if task.name==item['task_name']]
            if len(matches)>1:raise VerificationError('Duplicate task names found.')
            existing=client.tasks.retrieve(matches[0].id) if matches else None
            if existing is not None:
                # Existing annotations must match fully; never replace or repair them automatically.
                ann=existing.get_annotations()
                if ann.shapes or ann.tracks or ann.tags:
                    result=verify_task(existing,item)
                    state['verified_tasks'].append(result)
                    (OUT/f'seq{seq}_import_verification.json').write_text(json.dumps(result,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
                    private.write_text(json.dumps(state,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
                    print(f"Reused verified {item['task_name']}: task{result['task_id']}, jobs{result['job_ids']}")
                    continue
                if existing.size:
                    meta=existing.get_meta()
                    if existing.dimension!='3d' or existing.size!=20 or len(meta.frames)!=20:
                        raise VerificationError('Existing empty-annotation task has unexpected data; stop before writes.')
            # Delegate creation/upload/annotation conversion to the unchanged original script.
            environment={**os.environ,'PYTHONUTF8':'1','CVAT_PASSWORD':password}
            result=subprocess.run([sys.executable,'-X','utf8','scripts/push_cvat_labels.py','create',
                '--seq',item['directory'],'--zip',item['zip'],'--group','NHOM47','--host','http://localhost:8080',
                '--user',username],cwd=ROOT,env=environment)
            environment.pop('CVAT_PASSWORD',None)
            if result.returncode:raise VerificationError(f'seq{seq}: original import stopped; preserve partial task and inspect console.')
            matches=[task for task in client.tasks.list() if task.name==item['task_name']]
            if len(matches)!=1:raise VerificationError('Expected exactly one imported task.')
            verified=verify_task(client.tasks.retrieve(matches[0].id),item)
            state['verified_tasks'].append(verified)
            (OUT/f'seq{seq}_import_verification.json').write_text(json.dumps(verified,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
            private.write_text(json.dumps(state,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
            print(f"VERIFIED seq{seq}: task{verified['task_id']}, jobs{verified['job_ids']}; {verified['tracks']}tracks/{verified['visible_cuboids']}visible cuboids.")
    password=None
    state['status']='PASS_both_tasks_verified_human_QC_pending'
    private.write_text(json.dumps(state,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
    print('STOP: both imports verified; human QC required. No images/holdout/Git actions were performed by this helper.')
    return 0


if __name__=='__main__':
    try:
        raise SystemExit(main())
    except VerificationError as error:
        print('STOP: '+str(error),file=sys.stderr)
        raise SystemExit(1)
    except (EOFError,KeyboardInterrupt):
        print('Stopped before further actions; no credentials saved.',file=sys.stderr)
        raise SystemExit(1)
    except Exception as error:
        print(f'STOP ({type(error).__name__}); inspect local CVAT status, no credential details printed.',file=sys.stderr)
        raise SystemExit(1)
