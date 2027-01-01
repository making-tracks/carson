
# Carson | Learning Log

## Learning at the Meadow Institute

I am keeping this learning log partly because I want to be able to return to a project and remember not only what I did, but why I did it.

There is a considerable difference between following a set of instructions and understanding what those instructions achieve. I am discovering that some of my most useful learning happens when things do not go according to plan.

I am sharing the log because another beginner might encounter some of the same difficulties. It might be useful to know that getting lost, making mistakes and having to go back a few steps are all part of the process.

---

# Day One | 24 December 2026

## Christmas Eve with Carson

Carson is my Christmas project, a Pimoroni Enviro Urban environmental monitoring board based on the Raspberry Pi Pico W.

Having spent the previous few days working with Hamilton, my wildlife camera, I decided to put that project aside temporarily and concentrate on Carson.

My longer-term ambition is to develop a modular environmental monitoring system. Carson is an opportunity to begin understanding how environmental observations can be collected, stored, processed and made available for scientific investigation.

I also wanted to develop my understanding of Python, Thonny, GitHub and the Raspberry Pi.

## Checking the firmware

My first task was to establish what software was already installed on Carson.

Using Thonny, I examined the files on the Pico and found the existing configuration file, the Enviro software and directories for readings and uploads.

The MicroPython installation dated back to August 2022. I could not immediately establish which version of the Enviro software was installed.

This involved a little detective work. I examined the contents of some Python files and looked for version information. Not everything I expected to find was there.

Rather than work with an unidentified older installation, I decided to install the combined Pimoroni firmware package containing Enviro v0.2.0 and MicroPython v1.22.2.

I learnt how to put the Pico into BOOTSEL mode and transfer a UF2 firmware file.

There was a moment of uncertainty when attempting to import the Enviro software produced an error. This did not mean that the firmware installation had failed. I was trying to inspect the software while the board was in provisioning mode.

An important lesson was that the state of the device matters when communicating with it.

## Configuring Carson

With the firmware installed, I worked through Carson's provisioning process and established her initial configuration.

I began with local storage because I wanted first to establish that Carson could take genuine environmental measurements before introducing the additional complexity of wireless transmission and a server.

Carson took her first readings shortly before midday.

I was able to retrieve the timestamped files using Thonny. Suddenly, instead of a collection of electronic components and Python files, I had something that was producing scientific observations.

I could recognise the familiar structure of a dataset, even if I did not yet understand all the technology responsible for producing it.

## From observations to a dashboard

The individual readings needed to be brought together into a format that could be analysed.

This introduced me to CSV files and the idea of using Python to combine measurements.

The principle was familiar from my experience as a quantitative researcher. What was unfamiliar was the process of getting the observations from an electronic device into a form that I could work with.

I began exploring Streamlit, which allows Python programmes to produce browser-based applications.

We created an initial dashboard that could read a CSV file and display the environmental observations graphically.


## Moving beyond a USB connection

Once I had established that Carson could collect data, I wanted to remove the need to connect her to Kare, my MacBook, each time I wanted to retrieve the observations.

The obvious solution was to use Amazing Grace, my Raspberry Pi server.

Carson could transmit her observations wirelessly to an HTTP receiver running on the server.

We developed a small Python programme to receive incoming messages and store them in a JSONL file.

This introduced another unfamiliar file format. Each line in the JSONL file contains a complete structured message, including the measurement timestamp and the sensor readings.

We also developed an exporter to convert these messages into a conventional CSV table.

By the afternoon, the receiver and exporter were on Amazing Grace, and Carson was transmitting her observations over Wi-Fi.

I had not yet automated the complete journey from receiving the data to displaying it.

## Thinking about measurement frequency

Carson was taking measurements every fifteen minutes.

We discussed the distinction between taking a measurement and transmitting it. Wireless communication consumes energy, and there may be little reason for a remote environmental monitor to transmit every measurement immediately.

For a future outdoor deployment, I might prefer regular measurements with a much less frequent upload.

I would also like to investigate whether it is possible to request an additional upload when needed.

These are different questions from how often the dashboard is refreshed.

## First concerns about the measurements

The initial temperature readings appeared too high when compared with my room thermometers.

I also wanted to understand how the microphone readings might eventually be expressed in decibels.

I decided not to rush into applying corrections.

As a researcher, I know that measurement quality matters. A beautifully presented graph is not particularly useful if the underlying measurements are unreliable.

Calibration will need to be treated as a separate investigation.

## What I learnt on Day One

- How to inspect and update firmware on a Pico.
- The distinction between firmware, configuration and Python programmes.
- How Thonny communicates with a microcontroller.
- How environmental observations can be stored as individual records.
- Why we might convert JSONL data into a CSV.
- How Python can be used to create a browser-based dashboard.
- Why measurement frequency and upload frequency are different.
- The importance of understanding a process before trying to automate it.

Carson was working by the end of Christmas Eve, but there was still a considerable amount I wanted to understand.

---

# Day Two | 25 December 2026

## Christmas morning

I was rather curious about what had happened while I was asleep.

Had Carson continued taking readings? Had Amazing Grace received them? Would there be enough data to produce an interesting graph?

The objective for today was to automate the process so that I could eventually look at Carson's observations from my phone without having to switch on Kare or move files between computers.

## Finding the overnight observations

We began by searching for the original JSONL file.

After connecting to Amazing Grace, I found the file in the existing Carson directory.

There were 84 recorded observations when I first examined it.

Carson had been busy overnight.

This was a rather useful reminder that the computer on which I am developing a programme is not necessarily the computer on which that programme is running.

## Learning my way around Bash

I am still very much a beginner with Bash and the Terminal.

During the investigation, I used:

- `pwd` to establish my current working directory.
- `ls -lh` to examine files, sizes and modification dates.
- `find` to locate a particular file.
- `wc -l` to count lines.
- `head` and `tail` to examine the beginning and end of files.

I also discovered that `wc` stands for word count, although it can count lines, characters and bytes as well.

Understanding what these abbreviated commands mean makes them much easier for me to remember.

The directory listing was particularly useful because the modification dates told a story. The original data file had been updated throughout the night, whereas the CSV had not.

The receiver was doing its job. The exporter still needed to be run manually.

## Revisiting the dashboard

I ran the exporter on Amazing Grace and copied the resulting CSV to Kare using `scp`.

By this stage there were 85 observations in the exported table, which contained 86 lines because of the header.

I then encountered an unexpected problem when trying to launch the dashboard on Kare. The `python3` command prompted an installation of Apple's developer tools.

Rather than install additional software immediately, we investigated.

Using `which` and `find`, I discovered that Thonny already contained its own Python 3.14 interpreter. Streamlit was installed there too.

We used that interpreter directly and successfully opened the dashboard.

I learnt that having Python installed on a computer does not necessarily mean that Terminal knows which Python interpreter I want it to use.

I also picked up some useful Finder shortcuts for copying pathnames and going directly to a particular folder. These make the relationship between Finder and Terminal considerably less mysterious.

## Looking at the data

The humidity chart was particularly interesting.

I could identify changes that appeared to correspond with cooking on Christmas Eve, making tea in the morning and the kettle being used again later.

These were observations in my own surroundings that I could relate to events in the dataset.

Of course, identifying a possible association is not the same as establishing a causal relationship. Nevertheless, it was fascinating to see these patterns emerge.

It also gave me the idea of maintaining an environmental event log so that I can compare activities with recorded measurements.

This is probably the part of the project that excites me most. I want to use these devices to ask interesting questions, not simply admire the technology.

## Lists with real data

My Mimo lessons have recently introduced Python lists.

We used three genuine humidity observations from Carson:

```python
humidity = [50.36, 50.37, 51.22]
```

I practised retrieving observations using their indices.

I understood why `humidity[1]` returns the second observation and why `humidity[-1]` is particularly useful when I want the most recent reading in a list.

We explored:

```python
len(humidity)
max(humidity)
min(humidity)
sum(humidity)
```

I knew immediately how to calculate the range and arithmetic mean using these functions.

The statistical concepts are familiar to me. The challenge is learning to express them in Python.

It was satisfying to discover that my existing knowledge provides a useful starting point.

## Understanding running processes

The next task was to establish whether Amazing Grace was already managing the receiver automatically.

Using `ps`, I identified the running receiver process.

I learnt about process identification numbers, parent processes and the distinction between a process running within a Terminal session and one managed by Linux.

The original receiver had started yesterday and had survived the closure of its SSH connection. However, it was not configured as a dedicated service that would start again automatically after a reboot.

This introduced me to systemd.

I recently purchased a book about Linux which I think contains a chapter on systemd. I suspect the chapter will make considerably more sense now that I have practical experience of using it.

## Creating my first systemd service

We created a receiver service definition using Nano.

The service definition tells Linux:

- Where the Python programme is located.
- Which programme to run.
- Which directory it should work in.
- What to do if the programme fails.

We checked the definition before activating it.

I learnt about `systemctl`, reloading service definitions and enabling services.

We also enabled lingering so that my personal services could continue operating without an active login.

Once the new service was ready, we identified and stopped the original receiver process and started its replacement.

I was interested to discover that the `kill` command normally sends a request for a process to terminate. It does not mean that the programme or its files are being deleted.

The new receiver was reported as active and running.

The important test was whether the next genuine observation would arrive.

At 10:45, it did.

## Improving the exporter

Before automating the exporter, I examined its Python code.

I could recognise several things I had been learning:

- Lists of field names.
- Dictionaries.
- Loops.
- Indexing and slicing.
- Functions for counting observations.

I learnt that opening a file in write mode empties its existing contents before writing the new material.

This could create a problem if the dashboard wanted to read the CSV while the exporter was still writing it.

We modified the programme to write a temporary file first and replace the original CSV only after writing had finished.

I accidentally deleted the contents of the programme while editing it in Nano.

Fortunately, I had made a backup.

After restoring the code, I received a Python error because I had omitted the first import statement:

```python
import csv
```

I corrected the mistake and successfully exported the observations.

It was a reminder that an error message can be helpful. I need to learn to read these messages carefully rather than immediately assume I have made some dreadful mistake.

I also learnt why making a backup before editing a working programme is such a sensible habit.

## Introducing a timer

The receiver needs to listen continuously, but the exporter only needs to run occasionally.

We created a one-shot service for the exporter and a separate timer to activate it every five minutes.

I rather like the distinction:

- A service defines what needs to happen.
- A timer defines when it should happen.

When I examined the timer, Amazing Grace displayed both the previous and the next scheduled export.

The first automatic export completed shortly after eleven o'clock and produced a CSV containing 90 observations.

I was delighted to see the familiar export message without having had to run the Python programme myself.

There was a further small diversion when the command to inspect the systemd journal did not find any journal files.

Instead of assuming that the export had failed, we examined the service status, which confirmed that the programme had completed successfully.

There can be several ways of establishing whether something has worked.

## Giving Amazing Grace a dashboard

The last major objective was to move the dashboard onto Amazing Grace.

We created a Python virtual environment for the Carson project and installed Pandas and Streamlit.

There were a remarkable number of packages being downloaded, some of which I recognised.

Coming from R, I am familiar with the idea of packages depending on other packages.

We adapted the dashboard so that it no longer asked me to upload a CSV manually. Instead, it reads the data file directly from the server.

We also included a Refresh data button that asks the existing export service to process any recently received observations.

The receiver, exporter and dashboard are now separate programmes with different responsibilities.

## Viewing Carson on my phone

I wanted to show Kevin what we had achieved.

I opened the dashboard on my phone and, after initially entering the address into a Google search rather than the browser's address bar, successfully connected to Amazing Grace.

It was quite a moment.

At the beginning of the morning I had been transferring files between computers. Now I could examine Carson's observations directly from my phone.

We created a final systemd service to keep the dashboard available independently of the Terminal.

I also noticed that the chart's tooltip displayed the measurement date but not the precise time. We adapted the chart using Altair so that it could show individual measurement timestamps.

I am beginning to appreciate the advantages of developing my own software. I can change it to suit the questions I want to ask.

## Documenting the project on GitHub

By lunchtime, Carson had her own GitHub repository.

I uploaded the three working Python programmes, expanded the README and created a link to the original Pimoroni Enviro project.

This was my first opportunity to link one of my GitHub projects to someone else's work.

We also created a folder containing generalised systemd service definitions and began documenting the installation process and the problems we encountered.

I am learning that a GitHub repository is about considerably more than storing code.

It provides a means of explaining a project, acknowledging the people whose work made it possible, documenting decisions and recording the development of an idea.

I hope Carson will be useful to someone who is embarking on a similar learning journey.

## What I learnt on Day Two

- How to identify the computer on which a programme is running.
- How to navigate directories and examine files using Bash.
- How to transfer files securely between computers.
- How to locate and select a Python interpreter.
- How to apply Python lists to genuine scientific observations.
- How to examine running processes.
- How systemd services and timers work together.
- Why temporary files can make data processing safer.
- How to create and use a Python virtual environment.
- How to host a browser-based application on a Raspberry Pi.
- How to organise and document a project on GitHub.

## Where next?

The initial Carson build has achieved what I wanted.

Carson takes environmental measurements and sends them to Amazing Grace. The server receives the observations, preserves the original data, regenerates the CSV and hosts an interactive dashboard.

The system is configured to operate independently of Kare. I still need to complete its longer-term reliability tests, including recovery after a reboot.

There is also plenty of scientific work to do:

- Investigate temperature calibration.
- Explore sound measurement and calibration.
- Maintain an environmental event log.
- Investigate battery consumption and upload frequency.
- Mount Carson in her Stevenson screen.
- Begin collecting outdoor environmental observations.

Carson is also helping me think about the architecture of Simpson, my much more ambitious environmental monitoring project.

## Reflection after two days

I have learnt a great deal over these two days, although I would certainly not claim to have mastered Python or Linux.

There are still commands I would struggle to remember without referring to my notes. There have been moments when I have felt rather lost, particularly when several unfamiliar things have happened at once.

However, there have also been moments when something has clicked.

I recognised familiar statistical ideas within Python, began to understand why different computers had different responsibilities and saw how small programmes could be combined to form a working system.

I particularly enjoyed discovering that some of the problems we encountered could be investigated using tools I was only just learning to use.

I think the important thing is not whether I could reproduce the entire project tomorrow without assistance. It is whether I understand more today than I did yesterday, and whether that knowledge will help me with my next project.

Two days ago, Carson was an unconfigured environmental sensor.

Today, she is quietly collecting scientific observations in the background while I get on with other things.

I find that rather extraordinary.

Christmas Day, 2026  
Lisa Alston  
Meadow Institute

## New Year's Day, 2027 | What counts as a missing reading?

This morning I opened a file containing 751 observations and found no missing values. Then it struck me that if Carson had missed a reading altogether, there would be no row in which to find an empty cell.

The first few intervals looked decidedly odd. Then I remembered pressing the button on Christmas Eve to see whether she was working. I had become part of the experiment.

I kept those first four readings in the original file and left them out of the timing analysis. That gave me 747 routine observations and 746 gaps between them, exactly the number I expected over that period.

My knowledge of R came in handy, although I did keep putting things in the wrong order. My first Python dictionary earned its keep when I discovered that rounding everything to two decimal places made the standard deviation of the noise readings appear to be zero.

[My first two studies and the Python programmes](studies/README.md)

Next I want to find out how closely Carson's temperature readings agree with an independent thermometer.
