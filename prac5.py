
WINDOW_SIZE = 4      # Sender's sliding window size
TOTAL_FRAMES = 10    # Total number of frames to send

def sender():
    base = 0            # Oldest un-acknowledged frame
    next_frame = 0       # Next frame to be sent
    ack_received = [False] * TOTAL_FRAMES

    print("----- Sliding Window Protocol (Go-Back-N) : Sender -----")
    print(f"Window Size = {WINDOW_SIZE}, Total Frames = {TOTAL_FRAMES}\n")

    while base < TOTAL_FRAMES:
        # Send all frames within the current window
        while next_frame < base + WINDOW_SIZE and next_frame < TOTAL_FRAMES:
            print(f"Sender: Sending frame {next_frame}")
            next_frame += 1

        # Simulate reception of a cumulative ACK for 'base' frame
        print(f"Receiver: ACK received for frame {base}")
        ack_received[base] = True
        base += 1        # Slide the window forward
        print(f"Sender: Window slides. New base = {base}\n")

    print(f"All {TOTAL_FRAMES} frames transmitted and acknowledged successfully.")

if __name__ == "__main__":
    sender()
