Language: en (faster-whisper medium int8, VAD)

**[00:05.740]** So I'm going to talk about why in a host.

**[00:09.960]** If you don't already know why in a host,

**[00:11.580]** this is a self-hosting distribution

**[00:15.420]** trying to make self-hosting accessible to as many people

**[00:20.820]** as we can.

**[00:22.700]** So thanks to the organizer for selecting my tool,

**[00:25.100]** by the way.

**[00:28.020]** So before I go into what actually does why in a host,

**[00:31.340]** I want to spend some time to recall the motivation

**[00:35.700]** behind the why in a host and why we are so passionate on why

**[00:40.300]** we think this is important to democratize self-hosting.

**[00:46.770]** So you probably already know those terms, surveillance

**[00:50.550]** capitalism and global surveillance madness.

**[00:53.610]** I'm not going to recall why this is so bad.

**[00:57.410]** I think we have been discussing this

**[00:59.230]** in the force community for like 10 years now.

**[01:02.330]** So just as a summary, if you don't know how bad it is,

**[01:06.810]** basically just remember that they want our souls.

**[01:09.850]** They want everything, every data about you.

**[01:13.810]** They want every piece of data that they

**[01:16.290]** can gather just to try to get a grasp on what makes us

**[01:20.570]** individuals and what makes us society.

**[01:24.330]** And the way they gather this data

**[01:28.170]** is through this heavy cloud of proprietary and centralized

**[01:35.930]** services.

**[01:37.090]** So I think I don't have to explain what these services

**[01:41.730]** are.

**[01:42.570]** We all know them.

**[01:44.690]** But I think the point where we are at

**[01:49.330]** is that the general public is becoming quite aware

**[01:53.170]** that this is an issue, right?

**[01:54.730]** This cannot go on forever.

**[01:56.730]** We need to find some alternatives to this.

**[01:59.970]** So I see a lot of people giving

**[02:04.090]** talks about why the GaFAMs are bad

**[02:06.130]** and why the Google Empire is bad and the NSA and so on.

**[02:09.650]** And then people ask, but what should we do?

**[02:12.850]** And actually, it's not quite obvious yet

**[02:15.570]** what is the answer to those online services.

**[02:18.490]** There are some answers to other things

**[02:20.690]** like using Linux and F-Groid and so on.

**[02:24.530]** But for those services online, what are alternatives?

**[02:29.330]** And when we speak of alternatives,

**[02:31.010]** we want them to be concrete and straightforward

**[02:34.530]** and to be alternative, not just for nerds, right?

**[02:36.970]** We want your parents should be able to use them,

**[02:42.210]** your children and your friends, and not just us

**[02:45.650]** as technical people.

**[02:48.570]** So let's try to take it seriously on a big scale.

**[02:54.010]** If Google disappeared tomorrow,

**[02:56.290]** what would we say to people?

**[02:57.690]** What would we tell them to use as services

**[03:03.250]** so that they can have the same services as they

**[03:06.210]** do on Google and Facebook and other things?

**[03:09.650]** So how would we build this decentralized internet, right?

**[03:14.050]** And so far, it's not quite obvious

**[03:16.290]** what we would say to people if Google disappeared tomorrow.

**[03:21.250]** And it's not really because we lack building blocks,

**[03:24.970]** right?

**[03:25.470]** We have all those amazing fast software,

**[03:28.950]** which is already working and already delivering quality

**[03:32.670]** services comparable to what the Google Empire provides,

**[03:37.790]** for instance.

**[03:39.350]** So I just put my favorite here,

**[03:40.950]** but of course, there are a lot of them.

**[03:44.990]** But so I think what we miss is a way

**[03:47.830]** to bind these services together,

**[03:50.190]** because people, they don't want to hear that.

**[03:53.670]** Instead, in order to get rid of Google,

**[03:55.590]** they should go to like 20 different websites,

**[03:58.630]** each of them serving a different service.

**[04:01.470]** We should have something to bind them together

**[04:04.470]** so that you can just go somewhere else where

**[04:08.310]** the services are free and open and ethical.

**[04:13.590]** And that would be nice.

**[04:15.030]** So do we have something that we could call

**[04:16.950]** like a liberal platform or several liberal platforms

**[04:21.070]** that we could propose to people as alternatives to Google

**[04:25.590]** and other surveillance capitalism services?

**[04:30.150]** So in fact, there is a work which

**[04:32.790]** has been done by Framasoft.

**[04:34.590]** Actually, this is the example I will be talking about.

**[04:38.310]** Framasoft, if you don't know,

**[04:39.710]** it is a French association.

**[04:42.150]** And a few years ago, they started this de-Googleify

**[04:44.630]** campaign.

**[04:45.630]** So they took this map of services,

**[04:48.710]** of proprietary services.

**[04:50.430]** And one by one, they built an alternative

**[04:53.350]** to those services using free software

**[04:55.990]** and made it available to the general public.

**[05:00.710]** And it was quite successful, actually.

**[05:04.350]** And you can go on their website

**[05:06.030]** and find this list of services.

**[05:12.110]** And basically, you will obtain equivalent services

**[05:15.950]** to all those centralized services you find on Google.

**[05:23.640]** But there is several issues with this.

**[05:26.200]** And actually, the Framasoft people, they understand it.

**[05:29.760]** Because the point is not to have Framasoft

**[05:33.280]** as a replacement for Google, right?

**[05:35.240]** The point is decentralization.

**[05:37.160]** So we don't want to have a big entity

**[05:41.920]** as an alternative to Google.

**[05:43.160]** We want several smaller entities just

**[05:50.080]** to not have centralization of power.

**[05:52.160]** So this is why they started this Chateau Initiative

**[05:55.440]** in France, which is quite similar to the LibreStore

**[05:59.080]** project, I think.

**[06:00.480]** And this is what we want to do.

**[06:03.160]** We want to have a lot of various local entities,

**[06:07.360]** so Chateau and LibreStore and so on,

**[06:10.960]** which provide similar services to Framasoft.

**[06:13.120]** But to get this, we need to make it easy, actually,

**[06:16.400]** to replicate Framasoft model.

**[06:18.560]** It won't work otherwise.

**[06:19.720]** Otherwise, we will be just a few Chateau, a few LibreStore.

**[06:23.920]** And we won't be able to deliver a competitive

**[06:27.960]** alternative to the Google Empire

**[06:29.560]** and the whole surveillance capitalism ecosystem.

**[06:35.040]** And the second point is, what about emails

**[06:37.320]** on fast file storage?

**[06:39.160]** In fact, the Framasoft people, they

**[06:42.240]** were not quite able to address this issue.

**[06:44.680]** Like, what do we do with email on file storage

**[06:47.440]** to provide alternatives to Gmail, for instance,

**[06:49.520]** and Google Drive?

**[06:51.360]** And my point of view on this, my interpretation of this,

**[06:53.920]** is that it is way too complex and expensive

**[06:57.680]** for small scale third parties to build realistic

**[07:02.800]** and affordable and quality alternative to Gmail

**[07:07.040]** on Google Drive, for instance.

**[07:09.880]** So this is an issue.

**[07:10.960]** Like, what do we do with this?

**[07:12.480]** But of course, since I'm talking about what you know,

**[07:16.000]** what if you add your own server and your data

**[07:19.240]** on your own hard drives?

**[07:23.080]** And in fact, when you think about it,

**[07:25.000]** we have personal computers in everyday life.

**[07:28.520]** We even have pocket computers.

**[07:31.680]** But those things were not quite obvious

**[07:34.480]** when computing started when we had the first computers.

**[07:39.080]** Having a personal computer is just like a fantasy.

**[07:41.520]** What would you do with it?

**[07:43.600]** And what would you do when it breaks?

**[07:45.840]** And you don't have a PhD in electronics,

**[07:51.000]** so how are you going to fix it?

**[07:53.800]** So why not have personal servers, in fact?

**[07:58.560]** And one reason is that server administration

**[08:01.160]** is, of course, madness.

**[08:02.600]** This is complete hell.

**[08:05.160]** This is a time sink hole.

**[08:06.400]** You will spend your whole life doing this,

**[08:08.480]** and it is complicated as hell.

**[08:11.640]** But does it have to be like, again, we, at some point,

**[08:17.480]** it was not obvious that personal computers would exist.

**[08:22.000]** And I'm going to go one step further

**[08:24.400]** and say that we won't get rid of surveillance capitalism

**[08:28.320]** if only a technical elite is able to deploy and maintain

**[08:33.520]** servers.

**[08:34.200]** We don't have a professional army of friendly and ethical

**[08:39.000]** sysadmin ready to work for free against surveillance

**[08:42.000]** capitalism, right?

**[08:43.200]** So we need everybody we can get,

**[08:45.800]** and we need something that even your parents

**[08:49.640]** and your friends and your children,

**[08:51.280]** who don't necessarily know technology quite well,

**[08:55.920]** can use.

**[08:57.400]** Otherwise, you can build the best master

**[08:59.400]** on thing and activity pub and the best self-hosting software.

**[09:05.960]** But if nobody is able to deploy them and maintain them

**[09:09.400]** easily, it won't just scale against the Google Empire.

**[09:14.360]** So this is where Wionost comes in.

**[09:18.600]** And I doubt this Wionost can be seen as Ubuntu

**[09:21.520]** of self-hosting, right?

**[09:22.960]** And the idea is that before Ubuntu,

**[09:26.120]** basically, you had to know command line to use Linux.

**[09:30.680]** You couldn't put Linux in the hand of your parents

**[09:33.680]** and your children and your friends.

**[09:36.400]** And at some point, Ubuntu decided, OK,

**[09:39.200]** this Linux thing, it should be usable by the general public.

**[09:44.480]** So basically, how does it work?

**[09:45.960]** You're going to buy a machine.

**[09:48.080]** So if you want to self-host at home,

**[09:50.240]** you can use an ARM board or an old computer.

**[09:55.360]** And you can also buy a VPS online.

**[10:01.230]** And then you're going to download the pre-installed image

**[10:03.910]** that we provide.

**[10:05.270]** Or you can also just install Debian.

**[10:07.710]** And then on top of Debian, you can install Wionost.

**[10:13.450]** And so then once you install Wionost,

**[10:16.970]** you're going to get web administration interface,

**[10:20.170]** which we think is quite simple.

**[10:24.290]** And then you're going to be able to tell your friends

**[10:27.410]** to install a few apps in just a few clicks.

**[10:32.410]** So this should be a video, actually.

**[10:34.210]** I'm not sure why it's not working.

**[10:37.210]** But anyway, it's not.

**[10:40.010]** And then you're going to be able to give access

**[10:42.290]** to your friends.

**[10:42.810]** So again, this should be a video.

**[10:44.250]** I'm not sure why it's not working.

**[10:45.690]** But you can give access via user portal

**[10:49.250]** to the apps you install on Wionost.

**[10:53.490]** I want to try to make a small demo of how

**[10:56.490]** actually Wionost behaves.

**[10:59.290]** Not sure if I have so much time left.

**[11:01.370]** But anyway, so this is a server on which I just

**[11:06.650]** installed Wionost.

**[11:08.250]** So the first step is to run what

**[11:10.290]** we call the post installation.

**[11:11.650]** So in the post installation, you need to choose a domain.

**[11:15.370]** But hey, I don't have a domain name right now.

**[11:17.690]** So what can I do?

**[11:18.450]** I can use the free Wionost.me domain provided

**[11:23.210]** by the Wionost infrastructure.

**[11:25.770]** So let's say, let's call this force-dem.

**[11:32.560]** Wionost force-dem.

**[11:37.490]** And so it's going to be configured automatically,

**[11:39.850]** actually.

**[11:40.850]** So here, I need to choose a very secure domain password.

**[11:51.440]** And then let's go.

**[11:52.360]** So I know how to save this.

**[11:55.080]** And then it's going to configure and initialize

**[11:57.400]** basically the server.

**[12:01.000]** And the domain I chose, which I don't own yet,

**[12:04.680]** but it's going to be automatically configured.

**[12:06.600]** So you don't really need to configure any DNS recalls

**[12:09.560]** by end.

**[12:11.560]** So this is going to be taking like one or two minutes.

**[12:15.560]** So I'm cheating a bit because I

**[12:17.640]** have another server on which I just run the post installation

**[12:21.240]** and it finished.

**[12:23.640]** So I'm going to log in the Wionost interface.

**[12:31.670]** The first thing I'm going to do

**[12:33.210]** is to create a user for myself.

**[12:35.550]** So let's create a user called Alex.

**[12:39.990]** All X.

**[12:43.100]** So this user is going to receive an email.

**[12:46.260]** So Alex at force-dem 2019.north.me.

**[12:53.530]** Because in fact, I already have a fully functional email

**[12:57.290]** stock working just right after the post installation.

**[13:04.400]** So let's create this user.

**[13:05.680]** Yes, it's done.

**[13:07.360]** So I'm going to show you that you can just

**[13:10.240]** install various applications.

**[13:13.720]** So you see we have all this application catalog.

**[13:16.520]** This is just the official application.

**[13:20.510]** So I'm going to install Nextcloud.

**[13:26.430]** So I need to tell it where to install it.

**[13:29.150]** So it's going to be available at force-dem 2019.north.me

**[13:33.470]** slash Nextcloud.

**[13:35.030]** OK, this looks fine.

**[13:37.070]** Alex is going to be the admin, so install it.

**[13:40.710]** So it's going to take quite a while.

**[13:46.630]** I wanted to show you that you can configure Thunderbird

**[13:48.950]** automatically already.

**[13:54.150]** So you have to show you that you really

**[13:56.270]** have a working email stock.

**[13:59.830]** But anyway, I think I'm going to skip this

**[14:02.190]** to gain some time.

**[14:03.750]** So what I want to show is that after the installation

**[14:08.030]** finishes, basically you end up on this screen.

**[14:10.550]** Like in just two minutes, I can show you after I finish the talk.

**[14:13.670]** You end up on this screen with an already working Nextcloud.

**[14:17.790]** So just in a few minutes, the whole process.

**[14:22.670]** So basically what I showed you is that in 30 minutes or one

**[14:26.950]** hour, if you are not used to it,

**[14:28.710]** you can basically set up a fully functional server

**[14:31.750]** with several services, email, working, and XMPP,

**[14:38.470]** and other things.

**[14:39.870]** Also, you can install Let's Encrypt certificate.

**[14:41.870]** Obviously, I didn't show it, but it just take a few clicks.

**[14:46.950]** So a few numbers about the status of the project we are.

**[14:52.110]** We have right now something like 3,000 instances.

**[14:56.910]** We have a quite active community on the forum,

**[14:59.670]** and IRC, and other things.

**[15:02.430]** We are kind of a small team with basically 10

**[15:06.470]** regular contributors, or maybe like between 5 and 15,

**[15:10.270]** depending of the period.

**[15:12.190]** And we have more than 100 working applications,

**[15:15.790]** and quite a few more in testing or in progress.

**[15:20.990]** And our current goals in the project

**[15:23.070]** are to basically smooth even more the user experience

**[15:27.190]** and increase the robustness so that it's easier for people

**[15:32.550]** to have their server working and to diagnose issues

**[15:36.750]** and so on.

**[15:38.670]** We are trying to expand the user base, especially

**[15:41.070]** outside of France, because basically 90% of our users

**[15:46.150]** are in France.

**[15:47.630]** So if you are non-French, please use Waino host.

**[15:51.430]** And we also try to get funding.

**[15:53.750]** So if you have money, we have some paper for you.

**[15:57.910]** Please come to us.

**[16:00.190]** In fact, we just answered a call like two days ago.

**[16:03.990]** And we have quite a lot of happy users.

**[16:06.670]** So this is just a few of them saying how Waino

**[16:10.550]** host is great and everything.

**[16:13.150]** If you want to help us basically be a Wainoist user,

**[16:17.230]** this can be a first step, of course.

**[16:19.030]** Please organize like install parties.

**[16:21.630]** And please give us feedback on the user experience.

**[16:24.670]** Anything that is troublesome to you

**[16:27.310]** or that is frustrating to you, please tell us.

**[16:30.030]** This is very important for us.

**[16:33.230]** You can do quite a lot of other things,

**[16:34.990]** but I'm going to skip it.

**[16:37.230]** And yes, so the conclusion and the summary, once again,

**[16:40.310]** I really think that the first community is not

**[16:43.550]** conscious enough of how if we have the ambition

**[16:47.310]** to fight surveillance capitalism, we need

**[16:50.070]** and we must make it simple and reduce

**[16:52.990]** the technical and human cost of several administration.

**[16:56.110]** Otherwise, we won't be able to have all those

**[16:58.470]** liberal star things and self-hosting things.

**[17:01.550]** And people won't be able to have a realistic alternative

**[17:04.110]** to surveillance capitalism.

**[17:06.630]** And in fact, Wainoist shows that it can be done.

**[17:09.310]** We show that it's not just a fantasy.

**[17:12.270]** A lot of our users use Wainoost

**[17:18.150]** with limited technical knowledge.

**[17:20.510]** So not completely the general public,

**[17:24.750]** but we are getting there.

**[17:26.270]** And of course, there is so much to do.

**[17:28.830]** And for this, we need your help.

**[17:30.190]** So please, please help us.

**[17:35.960]** And thank you.

**[17:49.960]** You're at least the sixth speaker today

**[17:53.080]** who is talking about UX experience.

**[17:55.440]** UX.

**[17:56.320]** I'm pleased because I'm UX designer.

**[18:00.040]** Any questions?

**[18:05.000]** The hardware you show on which we should install

**[18:11.200]** Wainoost at home, like the OrangeP or RaspberryP,

**[18:17.880]** is using some micro SD card as a hard drive.

**[18:26.040]** And only one micro SD card is pluggable in those cards.

**[18:31.200]** And so what is done in Wainoost to have backups

**[18:38.200]** and maybe read or something with replications?

**[18:45.400]** Yes, so basically, for some other question,

**[18:49.640]** I think you refer to the danger of using SD card

**[18:52.320]** because it can corrupt easily.

**[18:54.760]** So what about backups and stuff like this?

**[18:58.800]** In fact, I have a few more slides.

**[19:00.880]** So we are indeed working on remote backup integration.

**[19:07.640]** This is something we are trying to get funded,

**[19:11.440]** but we will do it anyway eventually.

**[19:13.320]** It's just gonna take more time.

**[19:15.240]** So basically, the idea that you can have two people,

**[19:19.120]** each one of them with a server,

**[19:21.360]** and to increase the robustness of the backup system,

**[19:26.080]** instead of keeping the backup locally,

**[19:29.640]** then you can upload it on some friend server.

**[19:33.080]** Of course, encrypted and so on.

**[19:35.520]** So we are using bulk backup for this.

**[19:38.760]** We're forcing to use bulk backup for this

**[19:42.680]** and there is already some work.

**[19:44.440]** It's basically only integrated as an application right now,

**[19:47.160]** but we want to take it into the core of Wainoost

**[19:49.280]** so that it's directly available

**[19:51.840]** once you set up your instance.

**[19:54.440]** But basically, you would need a friend and say to him,

**[19:58.160]** I would like to host your backup on your server

**[20:01.680]** and in exchange, I can host your backups and so on.

**[20:06.560]** So if your server crash,

**[20:08.800]** you are able to retrieve the backup anyway.

**[20:14.430]** So thanks for the project.

**[20:17.390]** It's very good, very great.

**[20:19.110]** And I'm using for two years or something like that.

**[20:23.990]** It's my sister is using.

**[20:27.630]** And just one question.

**[20:30.070]** I see a few days ago that still the repo

**[20:34.550]** is based in the JSE released

**[20:37.750]** and I'm just surprised that it's not stretch.

**[20:45.070]** Debian, it's not compatible or can I upgrade my system

**[20:49.830]** and using still the repo for the JSE release?

**[20:54.950]** So you mean your instance is still on JSE?

**[20:57.590]** No, right now it's in stretch,

**[21:01.510]** but the repo for Unhost is still in JSE.

**[21:06.790]** Maybe I'm wrong, but the stable release of Unhost

**[21:12.950]** is still in JSE, right?

**[21:15.790]** No, no, no, we stopped working in JSE like six months ago.

**[21:19.910]** Okay, repo.unhost.org.

**[21:24.390]** Now I think it's, now it should be forge.winners.org

**[21:28.590]** if the migration succeeded and so on.

**[21:31.070]** It's a wrong, it's all the link.

**[21:36.790]** Well basically if you add an old system in JSE

**[21:40.430]** and run the proper migration thing to go to stretch,

**[21:43.750]** it should automatically update it.

**[21:45.350]** Okay, but I didn't do things with Unhost tools.

**[21:50.870]** Okay, so that's the issue.

**[21:53.630]** Okay, thanks.

**[22:07.360]** Hello, hello, okay.

**[22:09.200]** I have two question, but I think they're similar.

**[22:11.520]** So first one, I checked how it can be installed

**[22:14.640]** and I haven't found, is it possible somehow

**[22:16.920]** to install to Android device?

**[22:19.120]** Can I install on my phone and have a same interface?

**[22:22.600]** So yeah, can you repeat?

**[22:25.040]** Is it possible to install this, you know,

**[22:27.920]** on Android device?

**[22:29.680]** Oh, no.

**[22:30.720]** And no plan to support?

**[22:31.800]** Basically you need a Debian system, so.

**[22:36.840]** And, what?

**[22:39.680]** Okay, and the second question.

**[22:44.680]** I saw the app, so how much work I need to be able

**[22:49.920]** to install my own application and make it a part

**[22:53.440]** of this Unist setup?

**[22:55.280]** So what is required to make application work

**[22:59.200]** in this setup?

**[23:00.320]** Yes, so basically if you are thinking about hosting

**[23:04.200]** your own website, for instance, or like PHP

**[23:06.480]** or MySQL application, there is like an app,

**[23:12.320]** I don't know, template, like you can install the app

**[23:15.840]** and just using FileZilla as an SFTP client,

**[23:19.760]** you can upload the files.

**[23:21.440]** And if you are thinking about a more complex application

**[23:24.320]** like, I don't know, Node.js application

**[23:26.280]** or something very specific, basically the philosophy

**[23:29.840]** is that if you are able to install the application by hand

**[23:34.360]** in the command line, then you can basically copy paste

**[23:37.640]** all the command you type into a script

**[23:41.680]** and this is a good start for a Unist application.

**[23:45.160]** Then you can refine it and making it more generic

**[23:48.960]** and robust, but basically if you are able to install

**[23:51.960]** it by hand, you are quite close to being able

**[23:55.640]** to create a Unist application.

**[24:00.530]** There is documentation online in the Wainino documentation.

**[24:04.210]** Sorry, time's up.

**[24:07.490]** Thank you.

**[24:22.220]** Okay, my question is just the hardest part for me,

**[24:26.820]** self-hosting with Wainino host is not Wainino host,

**[24:29.700]** but it's working with the limitation of the ISP

**[24:33.460]** and do you have plans to try to help with that

**[24:40.100]** or work with ISPs?

**[24:41.980]** In fact, I was not able to fit the internet cube thing

**[24:45.500]** in the presentation, but basically the internet cube thing

**[24:48.860]** is trying to make and to create a plug and play device

**[24:52.500]** that you can just put in the end of the general public

**[24:56.220]** and they will plug it at home

**[24:57.940]** and it will be working right away.

**[24:59.700]** So how does it happen?

**[25:01.060]** Well, we use basically a VPN from the FDN federation.

**[25:06.660]** So this is like associative ISP in France,

**[25:09.780]** but it could also work with German associative ISP,

**[25:13.940]** I don't know.

**[25:15.340]** And basically you get, well, thanks to the VPN,

**[25:18.940]** you actually bypass all the ISP restrictions.

**[25:22.900]** So for instance, like the port 25 for email.

**[25:29.630]** Thank you.

**[25:43.810]** A speaker in the.

