"""Read-only verification of the Day27 seq01 task; never requests image data."""
import datetime
import hashlib
import json
import math
import os
from pathlib import Path
import sys

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))
from scripts.push_cvat_labels import _frame_map_from_task, build_tracks_payload


class VerificationError(ValueError):
    """A safe diagnostic produced by this verifier, never an HTTP response."""


def compare_shape(expected, observed):
    # SDK response models wrap type in ShapeType; compare its wire value.
    shape_type = getattr(observed.type, 'value', observed.type)
    if (expected['frame'], expected['type'], expected['outside'], expected['occluded']) != (observed.frame, shape_type, observed.outside, observed.occluded):
        raise VerificationError('Shape metadata mismatch')
    if len(observed.points) != 16 or not all(math.isclose(a, b, abs_tol=1e-6, rel_tol=1e-7) for a, b in zip(expected['points'], observed.points)):
        raise VerificationError('Cuboid geometry mismatch')


def verify():
    from cvat_sdk import make_client

    labels_path = ROOT / 'data/sequence_01/labels.json'
    with make_client('http://localhost:8080', credentials=(os.environ['D27_CVAT_USER'], os.environ['CVAT_PASSWORD'])) as client:
        matches = [t for t in client.tasks.list() if t.name == 'D27-NHOM47-seq01']
        if len(matches) != 1:
            raise VerificationError('Expected exactly one seq01 task')
        task = client.tasks.retrieve(matches[0].id)
        meta = task.get_meta()
        if task.dimension != '3d' or task.size != 20 or len(meta.frames) != 20:
            raise VerificationError('Unexpected task dimension or frame count')
        if any(frame.related_files != 3 for frame in meta.frames):
            raise VerificationError('Expected three related camera files per frame')
        car = next(label for label in task.get_labels() if label.name == 'Car')
        attr = next(a for a in car.attributes if a.name == 'track_id')
        expected = build_tracks_payload(labels_path, _frame_map_from_task(task), car.id, attr.id)
        ann = task.get_annotations()
        if ann.shapes or ann.tags or len(ann.tracks) != len(expected):
            raise VerificationError('Unexpected annotation counts')
        actual = {}
        for track in ann.tracks:
            key = next(a.value for a in track.attributes if a.spec_id == attr.id)
            if key in actual or track.label_id != car.id:
                raise VerificationError('Duplicate track ID or unexpected label')
            actual[key] = track
        shape_count = 0
        for track in expected:
            key = track['attributes'][0]['value']
            observed = actual[key]
            wanted = sorted(track['shapes'], key=lambda item: item['frame'])
            found = sorted(observed.shapes, key=lambda item: item.frame)
            if len(wanted) != len(found) or observed.frame != track['frame']:
                raise VerificationError('Track/frame mismatch')
            for left, right in zip(wanted, found):
                compare_shape(left, right)
                shape_count += 1
        receipt = {
            'recorded_at': datetime.datetime.now().astimezone().isoformat(timespec='seconds'),
            'actor': 'local helper invoking original lab script and read-only verifier',
            'task_name': task.name, 'task_id': task.id,
            'task_url': f'http://localhost:8080/tasks/{task.id}',
            'frames': len(meta.frames), 'related_files': sum(f.related_files for f in meta.frames),
            'tracks': len(ann.tracks), 'tracked_shapes': shape_count,
            'source_labels_sha256': hashlib.sha256(labels_path.read_bytes()).hexdigest(),
            'verification': 'PASS: metadata and cuboid payload match original conversion',
            'human_T1_observation': 'pending', 'images_requested_by_verifier': 0,
        }
    output = ROOT / 'local/cvat_seq01_import.json'
    output.parent.mkdir(exist_ok=True)
    output.write_text(json.dumps(receipt, ensure_ascii=False, indent=2)+'\n', encoding='utf-8')
    print(json.dumps(receipt, ensure_ascii=False, indent=2))


if __name__ == '__main__':
    try:
        verify()
    except VerificationError as error:
        print(f'Verification stopped: {error}; no successful receipt written.', file=sys.stderr)
        raise SystemExit(1)
    except Exception as error:
        print(f'Verification stopped ({type(error).__name__}); no successful receipt written.', file=sys.stderr)
        raise SystemExit(1)
