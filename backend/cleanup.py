import os
import time

CLIPS_FOLDER = "clips"
MAX_AGE_HOURS = 24


def cleanup_old_clips():

    if not os.path.exists(
        CLIPS_FOLDER
    ):
        return

    now = time.time()

    for filename in os.listdir(
        CLIPS_FOLDER
    ):

        file_path = os.path.join(
            CLIPS_FOLDER,
            filename
        )

        if not os.path.isfile(
            file_path
        ):
            continue

        age_hours = (
            now
            - os.path.getmtime(
                file_path
            )
        ) / 3600

        if age_hours > MAX_AGE_HOURS:

            try:

                os.remove(
                    file_path
                )

                print(
                    f"Deleted old clip: "
                    f"{filename}"
                )

            except Exception as e:

                print(
                    f"Failed to delete "
                    f"{filename}: {e}"
                )