import os
from PIL import Image


class GifMaker:
    """
    A class to handle the creation of animated GIFs from local image files.
    """

    def __init__(self, input_directory=".", output_filename="result.gif"):
        self.input_directory = input_directory
        self.output_filename = output_filename
        self.valid_extensions = ('.png', '.jpg', '.jpeg')

    def create_animation(self, duration_ms=500, loop_count=0):
        """
        Processes images and saves the final GIF file.

        :param duration_ms: Time per frame in milliseconds.
        :param loop_count: 0 for infinite, any other number for specific loops.
        """
        try:
            # Step 1: Gather and sort image files
            images = [f for f in os.listdir(self.input_directory)
                      if f.lower().endswith(self.valid_extensions)]
            images.sort()  # Ensure logical sequence (e.g., 1.png, 2.png)

            if not images:
                print(f"Error: No valid images found in {self.input_directory}")
                return

            print(f"Found {len(images)} images. Processing...")

            frames = []
            for img_name in images:
                img_path = os.path.join(self.input_directory, img_name)
                new_frame = Image.open(img_path)

                # Step 2: Ensure all frames are the same size as the first frame
                if not frames:
                    first_size = new_frame.size
                    frames.append(new_frame)
                else:
                    # Resize logic to prevent GIF distortion
                    resized_frame = new_frame.resize(first_size, Image.Resampling.LANCZOS)
                    frames.append(resized_frame)

            # Step 3: Compile and save the GIF
            frames[0].save(
                self.output_filename,
                format='GIF',
                append_images=frames[1:],
                save_all=True,
                duration=duration_ms,
                loop=loop_count
            )
            print(f"Successfully created: {self.output_filename}")

        except Exception as e:
            print(f"An unexpected error occurred: {e}")


if __name__ == "__main__":
    # Configuration for the assignment
    maker = GifMaker(
        input_directory=".",  # Directory where images are stored
        output_filename="my_project.gif"
    )

    # Run the process (500ms = 0.5 seconds per frame)
    maker.create_animation(duration_ms=500)