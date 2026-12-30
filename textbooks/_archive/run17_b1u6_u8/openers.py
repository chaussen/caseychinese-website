#!/usr/bin/env python3
"""Every task line in Book 1 opens with the verb that says what to do (John, 31 Dec 2026: 题干开头用固定动词写清动作).

    python3 _archive/run17_b1u6_u8/openers.py      after patch_b1u678.py

Only the wording of the opening changes; what the child does is the same. instruction_check.py holds the rule.
"""
import json
import os
import sys

TB = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

# 'unit.exercise': (old opening as a guard, new Chinese, new Pinyin)
NEW = {
    '1.3': ('不看课文', '听一听：不看课文，指一指这句话是谁说的。', 'Tīng yi tīng: bú kàn kèwén, zhǐ yi zhǐ zhè jù huà shì shéi shuō de.'),
    '1.4': ('两个人演一演', '演一演：两个人，一个人说，一个人回答。', 'Yǎn yi yǎn: liǎng gè rén, yí gè rén shuō, yí gè rén huídá.'),
    '1.7': ('听老师读', '选一选：老师读，你看一看，这是汉字、拼音，还是英文？', 'Xuǎn yi xuǎn: lǎoshī dú, nǐ kàn yi kàn, zhè shì Hànzì, pīnyīn, háishi Yīngwén?'),
    '2.8': ('听老师读英文', '连一连：老师读英文，他们是谁？', 'Lián yi lián: lǎoshī dú Yīngwén, tāmen shì shéi?'),
    '8.15': ('听老师读', '排一排：老师读，小华先做什么，后做什么？写 A、B、C……', 'Pái yi pái: lǎoshī dú, Xiǎohuá xiān zuò shénme, hòu zuò shénme? Xiě A, B, C ……'),
    '1.9': ('说什么', '选一选：说什么？', 'Xuǎn yi xuǎn: shuō shénme?'),
    '1.10': ('看笔顺', '写一写：看笔顺，先描红。', 'Xiě yi xiě: kàn bǐshùn, xiān miáohóng.'),
    '1.11': ('跟老师读一读', '填一填：把“人、叫、是、再”填进句子里，每个字用一次，跟老师读一读。',
             'Tián yi tián: bǎ “rén, jiào, shì, zài” tián jìn jùzi lǐ, měi gè zì yòng yí cì, gēn lǎoshī dú yi dú.'),
    '1.13': ('照样子', '写一写：照样子写你的名字。', 'Xiě yi xiě: zhào yàngzi xiě nǐ de míngzi.'),
    '1.14': ('照第一句', '写一写：照第一句写两句话，整句写在格子里。第一句是例子。',
             'Xiě yi xiě: zhào dì-yī jù xiě liǎng jù huà, zhěng jù xiě zài gézi lǐ. Dì-yī jù shì lìzi.'),
    '1.17': ('拿一张名字卡', '猜一猜：拿一张名字卡（王老师、明明、小红），同学问，你答，猜猜你是谁。',
             'Cāi yi cāi: ná yì zhāng míngzi kǎ (Wáng lǎoshī, Míngming, Xiǎohóng), tóngxué wèn, nǐ dá, cāicai nǐ shì shéi.'),
    '1.18': ('跟老师读一读', '读一读：跟老师读，回答问题。', 'Dú yi dú: gēn lǎoshī dú, huídá wèntí.'),
    '1.22': ('用第二十一题', '说一说：用第二十一题问到的名字，给老师介绍一个同学。',
             'Shuō yi shuō: yòng dì-èrshíyī tí wèndào de míngzi, gěi lǎoshī jièshào yí gè tóngxué.'),
    '1.24': ('拿着第二十三题', '说一说：拿着第二十三题的名字卡，跟老师问好，跟两个同学问好，问一问他们的名字，再说“再见”，最后教大家用另一种语言说“你好”。',
             'Shuō yi shuō: názhe dì-èrshísān tí de míngzi kǎ, gēn lǎoshī wènhǎo, gēn liǎng gè tóngxué wènhǎo, wèn yi wèn tāmen de míngzi, zài shuō “zàijiàn”, zuìhòu jiāo dàjiā yòng lìng yì zhǒng yǔyán shuō “nǐ hǎo”.'),
    '2.9': ('他们是爸爸家', '选一选：他们是爸爸家的人，还是妈妈家的人？', 'Xuǎn yi xuǎn: tāmen shì bàba jiā de rén, háishi māma jiā de rén?'),
    '2.10': ('看笔顺', '写一写：看笔顺，在田字格里先描一个，再写两个。', 'Xiě yi xiě: kàn bǐshùn, zài tiánzìgé lǐ xiān miáo yí gè, zài xiě liǎng gè.'),
    '2.12': ('看小红的全家福', '选一选：看小红的全家福（小宝宝是男孩），有 / 没有。',
             'Xuǎn yi xuǎn: kàn Xiǎohóng de quánjiāfú (xiǎo bǎobao shì nánhái), yǒu / méiyǒu.'),
    '2.13': ('照第十二题', '写一写：照第十二题的样子写你自己的家，先补全句子，再完整抄写一遍。',
             'Xiě yi xiě: zhào dì-shí’èr tí de yàngzi xiě nǐ zìjǐ de jiā, xiān bǔquán jùzi, zài wánzhěng chāoxiě yí biàn.'),
    '2.14': ('再读课文', '读一读：再读课文《我的家》，选一选：对 / 不对。', 'Dú yi dú: zài dú kèwén 《Wǒ de jiā》, xuǎn yi xuǎn: duì / bú duì.'),
    '2.19': ('把你的家人', '画一画：把你的家人画出来，写上他们是谁。', 'Huà yi huà: bǎ nǐ de jiārén huà chūlai, xiě shàng tāmen shì shéi.'),
    '2.20': ('第一句和第三句', '写一写：第一句和第三句是样子。看第十九题的画，补全第二句和第四句，再把四句话抄写一遍。数字可以写 1、2、3。',
             'Xiě yi xiě: dì-yī jù hé dì-sān jù shì yàngzi. Kàn dì-shíjiǔ tí de huà, bǔquán dì-èr jù hé dì-sì jù, zài bǎ sì jù huà chāoxiě yí biàn. Shùzì kěyǐ xiě 1, 2, 3.'),
    '2.21': ('大家站成一圈', '说一说：大家站成一圈，一个接一个说，再问下一个同学：“你呢？”',
             'Shuō yi shuō: dàjiā zhàn chéng yì quān, yí gè jiē yí gè shuō, zài wèn xià yí gè tóngxué: “Nǐ ne?”'),
    '2.23': ('看同学', '问一问：看同学在第十九题画的家人，他们是哪国人？', 'Wèn yi wèn: kàn tóngxué zài dì-shíjiǔ tí huà de jiārén, tāmen shì nǎ guó rén?'),
    '2.24': ('拿着你的全家画', '说一说：拿着你的全家画，说说你的家。', 'Shuō yi shuō: názhe nǐ de quánjiā huà, shuōshuo nǐ de jiā.'),
    '3.6': ('两个人玩', '猜一猜：两个人玩“猜数字”，他想的是几？', 'Cāi yi cāi: liǎng gè rén wán “cāi shùzì”, tā xiǎng de shì jǐ?'),
    '3.10': ('看笔顺', '写一写：看笔顺，先描红，再数一数有几笔。', 'Xiě yi xiě: kàn bǐshùn, xiān miáohóng, zài shǔ yi shǔ yǒu jǐ bǐ.'),
    '3.13': ('看第十二题', '涂一涂：看第十二题的颜色，涂下面的数字，再写一写这一排是什么颜色的。',
             'Tú yi tú: kàn dì-shí’èr tí de yánsè, tú xiàmiàn de shùzì, zài xiě yi xiě zhè yì pái shì shénme yánsè de.'),
    '3.17': ('听老师读', '读一读：老师读文化角里的三句话，你用英文说一说。', 'Dú yi dú: lǎoshī dú wénhuàjiǎo lǐ de sān jù huà, nǐ yòng Yīngwén shuō yi shuō.'),
    '3.18': ('想一想第十七题', '说一说：想一想第十七题里的话，你们学校的校服是什么颜色的？在中国吉利不吉利？',
             'Shuō yi shuō: xiǎng yi xiǎng dì-shíqī tí lǐ de huà, nǐmen xuéxiào de xiàofú shì shénme yánsè de? Zài Zhōngguó jílì bu jílì?'),
    '3.19': ('二班', '读一读：二班也问了同学喜欢什么颜色。回答问题。', 'Dú yi dú: èr bān yě wèn le tóngxué xǐhuan shénme yánsè. Huídá wèntí.'),
    '3.21': ('画一张颜色表', '问一问：问四个同学，画一张颜色表，再数一数。', 'Wèn yi wèn: wèn sì gè tóngxué, huà yì zhāng yánsè biǎo, zài shǔ yi shǔ.'),
    '3.22': ('两个人演一演', '演一演：两个人，一个人给卡片，一个人要卡片。', 'Yǎn yi yǎn: liǎng gè rén, yí gè rén gěi kǎpiàn, yí gè rén yào kǎpiàn.'),
    '3.23': ('用第二十一题', '写一写：用第二十一题的表，先补全句子，再完整抄写一遍。',
             'Xiě yi xiě: yòng dì-èrshíyī tí de biǎo, xiān bǔquán jùzi, zài wánzhěng chāoxiě yí biàn.'),
    '3.24': ('全班一起', '做一做：全班一起做一张颜色表，每个人在自己喜欢的颜色下面画一个○。两个人一起，照第二十三题的样子说一说，用一只手比出数字。最后，老师说一种颜色，你指一指。',
             'Zuò yi zuò: quánbān yìqǐ zuò yì zhāng yánsè biǎo, měi gè rén zài zìjǐ xǐhuan de yánsè xiàmiàn huà yí gè ○. Liǎng gè rén yìqǐ, zhào dì-èrshísān tí de yàngzi shuō yi shuō, yòng yì zhī shǒu bǐ chū shùzì. Zuìhòu, lǎoshī shuō yì zhǒng yánsè, nǐ zhǐ yi zhǐ.'),
    '4.2': ('我们的身体', '连一连：看图，我们的身体能做什么？', 'Lián yi lián: kàn tú, wǒmen de shēntǐ néng zuò shénme?'),
    '4.3': ('这些字以前', '连一连：这些字以前是图画。看一看图片，把字和意思连起来。',
            'Lián yi lián: zhèxiē zì yǐqián shì túhuà. Kàn yi kàn túpiàn, bǎ zì hé yìsi lián qǐlai.'),
    '4.7': ('左手还是右手', '问一问：问四个同学，左手还是右手？把这张表填好，再数一数。',
            'Wèn yi wèn: wèn sì gè tóngxué, zuǒshǒu háishi yòushǒu? Bǎ zhè zhāng biǎo tián hǎo, zài shǔ yi shǔ.'),
    '4.8': ('把平时', '画一画：把平时不写字的那只手画下来，在手心画一颗红色的心，再把句子补完整。',
            'Huà yi huà: bǎ píngshí bù xiě zì de nà zhī shǒu huà xiàlai, zài shǒuxīn huà yì kē hóngsè de xīn, zài bǎ jùzi bǔ wánzhěng.'),
    '4.10': ('看字卡', '写一写：看字卡上的笔顺，数一数“头、手、大、小、长、很、什、么、们”每个字有几画，在田字格里每个字写一次。',
             'Xiě yi xiě: kàn zìkǎ shàng de bǐshùn, shǔ yi shǔ “tóu, shǒu, dà, xiǎo, cháng, hěn, shén, me, men” měi gè zì yǒu jǐ huà, zài tiánzìgé lǐ měi gè zì xiě yí cì.'),
    '4.12': ('看图', '抄一抄：看图，选一个字：只（用两次）、个（用两次）、张（用一次）。',
             'Chāo yi chāo: kàn tú, xuǎn yí gè zì: zhī (yòng liǎng cì), gè (yòng liǎng cì), zhāng (yòng yí cì).'),
    '4.13': ('看图', '选一选：看图，大、小、长。有一个字用两次。', 'Xuǎn yi xuǎn: kàn tú, dà, xiǎo, cháng. Yǒu yí gè zì yòng liǎng cì.'),
    '4.14': ('看答案', '写一写：看答案，写问题，把整句写在格子里。第一个是例子。写好了，拿这些问题去问同学。',
             'Xiě yi xiě: kàn dá’àn, xiě wèntí, bǎ zhěng jù xiě zài gézi lǐ. Dì-yī gè shì lìzi. Xiě hǎo le, ná zhèxiē wèntí qù wèn tóngxué.'),
    '4.15': ('自己写两个谜语', '写一写：自己写两个谜语，答案是身体的一部分。把整句写在格子里，再请同学猜一猜。第一个是例子，答案是牙。',
             'Xiě yi xiě: zìjǐ xiě liǎng gè míyǔ, dá’àn shì shēntǐ de yí bùfen. Bǎ zhěng jù xiě zài gézi lǐ, zài qǐng tóngxué cāi yi cāi. Dì-yī gè shì lìzi, dá’àn shì yá.'),
    '4.19': ('第一句是例子', '写一写：第一句是例子。照第十八题比的，写第二、第三句：你们的手、脚、头发一样不一样？第四句写家里人。把整句写在格子里。',
             'Xiě yi xiě: dì-yī jù shì lìzi. Zhào dì-shíbā tí bǐ de, xiě dì-èr, dì-sān jù: nǐmen de shǒu, jiǎo, tóufa yíyàng bu yíyàng? Dì-sì jù xiě jiā lǐ rén. Bǎ zhěng jù xiě zài gézi lǐ.'),
    '4.20': ('两个人演一演', '演一演：两个人，一个人做医生，一个人说哪里疼。', 'Yǎn yi yǎn: liǎng gè rén, yí gè rén zuò yīshēng, yí gè rén shuō nǎlǐ téng.'),
    '4.24': ('第二十三题', '写一写：第二十三题画的小怪物会说话！第一个是大头说的，是例子。你的小怪物说什么？把整句写在格子里。',
             'Xiě yi xiě: dì-èrshísān tí huà de xiǎo guàiwu huì shuōhuà! Dì-yī gè shì Dàtóu shuō de, shì lìzi. Nǐ de xiǎo guàiwu shuō shénme? Bǎ zhěng jù xiě zài gézi lǐ.'),
    '4.25': ('背对背', '说一说：背对背，看着第二十三题的画，说你的小怪物。同学听了，画在本子上。',
             'Shuō yi shuō: bèi duì bèi, kànzhe dì-èrshísān tí de huà, shuō nǐ de xiǎo guàiwu. Tóngxué tīng le, huà zài běnzi shàng.'),
    '5.2': ('看图', '连一连：看图，想一想。', 'Lián yi lián: kàn tú, xiǎng yi xiǎng.'),
    '5.3': ('看一看', '连一连：看一看这些字以前长什么样，把字和意思连起来。', 'Lián yi lián: kàn yi kàn zhèxiē zì yǐqián zhǎng shénme yàng, bǎ zì hé yìsi lián qǐlai.'),
    '5.9': ('两个人玩', '演一演：两个人玩，一个人选一张卡片，不说话，演一演；一个人猜。',
            'Yǎn yi yǎn: liǎng gè rén wán, yí gè rén xuǎn yì zhāng kǎpiàn, bù shuōhuà, yǎn yi yǎn; yí gè rén cāi.'),
    '5.10': ('看一看', '写一写：找一找“马、牛、朋、友、爱、他、她、这、那”，写在田字格里，每个字写一次。',
             'Xiě yi xiě: zhǎo yi zhǎo “mǎ, niú, péng, yǒu, ài, tā, tā, zhè, nà”, xiě zài tiánzìgé lǐ, měi gè zì xiě yí cì.'),
    '5.14': ('看图', '选一选：看图，会 / 不会。', 'Xuǎn yi xuǎn: kàn tú, huì / bú huì.'),
    '5.15': ('照第十四题', '写一写：照第十四题的样子，先补全句子，再完整抄写一遍。',
             'Xiě yi xiě: zhào dì-shísì tí de yàngzi, xiān bǔquán jùzi, zài wánzhěng chāoxiě yí biàn.'),
    '5.18': ('这些牌子', '读一读：这些牌子在动物园里。回答问题。', 'Dú yi dú: zhèxiē páizi zài dòngwùyuán lǐ. Huídá wèntí.'),
    '5.22': ('和同学', '问一问：和同学互问互答。', 'Wèn yi wèn: hé tóngxué hù wèn hù dá.'),
    '5.24': ('两个人玩', '猜一猜：两个人玩，一个人想一个动物，一个人问，猜它是什么。',
             'Cāi yi cāi: liǎng gè rén wán, yí gè rén xiǎng yí gè dòngwù, yí gè rén wèn, cāi tā shì shénme.'),
    '5.26': ('读第二十五题', '猜一猜：把第二十五题的谜语读给同学听，请他猜。猜好了，给同学看你画的动物。',
             'Cāi yi cāi: bǎ dì-èrshíwǔ tí de míyǔ dú gěi tóngxué tīng, qǐng tā cāi. Cāi hǎo le, gěi tóngxué kàn nǐ huà de dòngwù.'),
    '6.4': ('这儿有四份饭', '听一听：这儿有四份饭，谁吃哪个？连一连。', 'Tīng yi tīng: zhèr yǒu sì fèn fàn, shéi chī nǎge? Lián yi lián.'),
    '6.7': ('两个人演一演', '演一演：两个人，一个人请同学吃东西，一个人回答。', 'Yǎn yi yǎn: liǎng gè rén, yí gè rén qǐng tóngxué chī dōngxi, yí gè rén huídá.'),
    '6.10': ('奶奶去买菜', '填一填：奶奶去买菜。鸡蛋 · 茶 · 筷子 · 苹果 · 青菜（每个用一次）',
             'Tián yi tián: nǎinai qù mǎi cài. Jīdàn · chá · kuàizi · píngguǒ · qīngcài (měi gè yòng yí cì)'),
    '6.13': ('三个人分角色', '读一读：三个人分角色读课文，再回答问题。', 'Dú yi dú: sān gè rén fēn juésè dú kèwén, zài huídá wèntí.'),
    '6.17': ('看笔顺', '写一写：看笔顺，先描红。', 'Xiě yi xiě: kàn bǐshùn, xiān miáohóng.'),
    '6.19': ('看第十六题', '写一写：看第十六题的菜单，先补全句子，再完整抄写一遍。',
             'Xiě yi xiě: kàn dì-shíliù tí de càidān, xiān bǔquán jùzi, zài wánzhěng chāoxiě yí biàn.'),
    '6.20': ('照第一句', '写一写：照第一句用“可以”写两句话。第一句是例子。', 'Xiě yi xiě: zhào dì-yī jù yòng “kěyǐ” xiě liǎng jù huà. Dì-yī jù shì lìzi.'),
    '6.21': ('你家吃饭', '写一写：你家吃饭的时候是什么样的？把句子补完整，再读给同学听。',
             'Xiě yi xiě: nǐ jiā chīfàn de shíhou shì shénme yàng de? Bǎ jùzi bǔ wánzhěng, zài dú gěi tóngxué tīng.'),
    '6.23': ('两个人一起', '说一说：两个人一起想一想今天吃什么，用“吧”说。', 'Shuō yi shuō: liǎng gè rén yìqǐ xiǎng yi xiǎng jīntiān chī shénme, yòng “ba” shuō.'),
    '6.25': ('三个人演一演', '演一演：三个人演“在饭店”，用上第十九题写的话。每个客人点两样吃的、一样喝的，再说一句“我不要……，谢谢。”服务员把客人点的东西再说一遍。',
             'Yǎn yi yǎn: sān gè rén yǎn “zài fàndiàn”, yòng shàng dì-shíjiǔ tí xiě de huà. Měi gè kèrén diǎn liǎng yàng chī de, yí yàng hē de, zài shuō yí jù “wǒ búyào ……, xièxie.” Fúwùyuán bǎ kèrén diǎn de dōngxi zài shuō yí biàn.'),
    '7.2': ('看图', '连一连：看图。', 'Lián yi lián: kàn tú.'),
    '7.6': ('两个人玩', '猜一猜：两个人玩，一个人把小狗藏起来，一个人问，猜它在哪里。',
            'Cāi yi cāi: liǎng gè rén wán, yí gè rén bǎ xiǎogǒu cáng qǐlai, yí gè rén wèn, cāi tā zài nǎlǐ.'),
    '7.10': ('看图', '选一选：看图，在哪里？有一个词用两次，有一个词不用。', 'Xuǎn yi xuǎn: kàn tú, zài nǎlǐ? Yǒu yí gè cí yòng liǎng cì, yǒu yí gè cí búyòng.'),
    '7.15': ('看笔顺', '写一写：看笔顺，先描红。', 'Xiě yi xiě: kàn bǐshùn, xiān miáohóng.'),
    '7.16': ('看拼音', '写一写：看拼音，写汉字。', 'Xiě yi xiě: kàn pīnyīn, xiě Hànzì.'),
    '7.17': ('照样子', '写一写：照样子，先补全句子，再完整抄写一遍。', 'Xiě yi xiě: zhào yàngzi, xiān bǔquán jùzi, zài wánzhěng chāoxiě yí biàn.'),
    '7.18': ('照第一句', '写一写：照第一句写两句话。第一句是例子。', 'Xiě yi xiě: zhào dì-yī jù xiě liǎng jù huà. Dì-yī jù shì lìzi.'),
    '7.20': ('把你的教室', '画一画：把你的教室画出来，写上门、黑板、桌子、书、笔。在画的下面，再写三句话。',
             'Huà yi huà: bǎ nǐ de jiàoshì huà chūlai, xiě shàng mén, hēibǎn, zhuōzi, shū, bǐ. Zài huà de xiàmiàn, zài xiě sān jù huà.'),
    '7.21': ('先画一个大书包', '问一问：先画一个大书包，再问同学，把同学说的东西画出来。',
             'Wèn yi wèn: xiān huà yí gè dà shūbāo, zài wèn tóngxué, bǎ tóngxué shuō de dōngxi huà chūlai.'),
    '7.23': ('新同学来了', '说一说：新同学来了！请你带同学在教室里走一走，看一看。', 'Shuō yi shuō: xīn tóngxué lái le! Qǐng nǐ dài tóngxué zài jiàoshì lǐ zǒu yi zǒu, kàn yi kàn.'),
    '7.25': ('换一个同学', '说一说：换一个同学。看着第二十题的画，告诉同学四样东西在哪里。同学听一听，画在教室图上。比一比，再换一换。最后指一个你写的字，说一说是怎么写的。',
             'Shuō yi shuō: huàn yí gè tóngxué. Kànzhe dì-èrshí tí de huà, gàosu tóngxué sì yàng dōngxi zài nǎlǐ. Tóngxué tīng yi tīng, huà zài jiàoshì tú shàng. Bǐ yi bǐ, zài huàn yi huàn. Zuìhòu zhǐ yí gè nǐ xiě de zì, shuō yi shuō shì zěnme xiě de.'),
    '8.13': ('明明写了', '选一选：明明写了五张新年卡。每张卡给谁？', 'Xuǎn yi xuǎn: Míngming xiě le wǔ zhāng xīnnián kǎ. Měi zhāng kǎ gěi shéi?'),
    '8.16': ('看笔顺', '写一写：看笔顺，先描红。', 'Xiě yi xiě: kàn bǐshùn, xiān miáohóng.'),
    '8.17': ('先在田字格', '写一写：先在田字格里描一遍“春到我家”，再在红纸上写大一点，贴在教室门的上面。',
             'Xiě yi xiě: xiān zài tiánzìgé lǐ miáo yí biàn “chūn dào wǒ jiā”, zài zài hóng zhǐ shàng xiě dà yìdiǎn, tiē zài jiàoshì mén de shàngmiàn.'),
    '8.18': ('照第一句', '写一写：照第一句写两句话。第一句是例子。', 'Xiě yi xiě: zhào dì-yī jù xiě liǎng jù huà. Dì-yī jù shì lìzi.'),
    '8.19': ('给每个人', '写一写：给每个人写一句新年的话。想一想：用“你”“您”，还是“你们”？',
             'Xiě yi xiě: gěi měi gè rén xiě yí jù xīnnián de huà. Xiǎng yi xiǎng: yòng “nǐ” “nín”, háishi “nǐmen”?'),
    '8.22': ('和同学', '问一问：和同学互问互答。', 'Wèn yi wèn: hé tóngxué hù wèn hù dá.'),
    '8.23': ('明明读了', '演一演：明明读了第十四题的字条，给小红打电话。两个人演。',
             'Yǎn yi yǎn: Míngming dú le dì-shísì tí de zìtiáo, gěi Xiǎohóng dǎ diànhuà. Liǎng gè rén yǎn.'),
    '8.24': ('两个人演一演', '演一演：两个人，给奶奶拜年。', 'Yǎn yi yǎn: liǎng gè rén, gěi nǎinai bàinián.'),
    '8.25': ('请老师', '说一说：请老师做收卡的人。拿着第二十题的新年卡拜年，再说你家怎么过年：跟别的节日一样不一样？（最后一句可以说英文。）',
             'Shuō yi shuō: qǐng lǎoshī zuò shōu kǎ de rén. Názhe dì-èrshí tí de xīnnián kǎ bàinián, zài shuō nǐ jiā zěnme guònián: gēn biéde jiérì yíyàng bù yíyàng? (Zuìhòu yí jù kěyǐ shuō Yīngwén.)'),
}
# the two lines every unit test shares
TEST = {'看拼音，写汉字。': ('写一写：看拼音，写汉字。', 'Xiě yi xiě: kàn pīnyīn, xiě Hànzì.'),
        '自己写四句话。': ('写一写：自己写四句话。', 'Xiě yi xiě: zìjǐ xiě sì jù huà.'),
        '用汉字写一写。': ('写一写：用汉字回答。', 'Xiě yi xiě: yòng Hànzì huídá.')}


def main():
    path = os.path.join(TB, 'content_b1.json')
    raw = open(path, encoding='utf-8').read()
    D = json.loads(raw)
    done = set()
    for u in D['bands'][0]['units']:
        for b in u['blocks']:
            if b['type'] == 'exercises':
                for i in b['items']:
                    k = f"{u['unit_number']}.{i['n']}"
                    if k in NEW:
                        old, zh, py = NEW[k]
                        assert i['prompt_zh'].startswith(old), (k, i['prompt_zh'])
                        i['prompt_zh'], i['prompt_pinyin'] = zh, py
                        done.add(k)
            elif b['type'] == 'unit_test':
                for p in b['parts']:
                    if p['prompt_zh'] in TEST:
                        p['prompt_zh'], p['prompt_pinyin'] = TEST[p['prompt_zh']]
                    elif p['kind'] == 'choice_write' and p['prompt_zh'].startswith('用“'):
                        p['prompt_zh'] = '写一写：' + p['prompt_zh']
                        p['prompt_pinyin'] = 'Xiě yi xiě: ' + p['prompt_pinyin'][0].lower() + p['prompt_pinyin'][1:]
    assert done == set(NEW), sorted(set(NEW) - done)
    open(path, 'w', encoding='utf-8').write(json.dumps(D, ensure_ascii=False, indent=1) + ('\n' if raw.endswith('\n') else ''))
    print(f'openers: {len(done)} task lines reworded')


if __name__ == '__main__':
    sys.exit(main())
