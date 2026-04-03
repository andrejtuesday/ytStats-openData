import tkinter as tk
import matplotlib.pyplot as plt

# CHANNELS
# [0] category = 'Film and Animation'
# [1] join_date = '2017-05-21'
# [2] channel_id = 'UCBJuEqXfXTdcPSbGO9qqn1g'
# [3] channel_name = 'MagnusNation'
# [4] subscribers = '65100'
# [5] videos = '28'
# [6] subscriber_rank = '231223.0'

# TIMESERIES
# [0] channel_id
# [1] category
# [2] datetime
# [3] views
# [4] delta_views
# [5] subscribers
# [6] delta_subscribers
# [7] videos
# [8] delta_videos
# [9] activity

class Data_analyzer:
    def __init__(self):
        # canvas as output or extra info display
        self.main_window = tk.Tk()
        self.c = tk.Canvas(self.main_window, width=800, height=400, bg='white')
        self.c.grid(row=0, column=1)

    def load_channel_dataset(self):
        self.channel_dict = {}
        self.channel_dict_join_date = {}
        with open('datasets/channels.tsv') as f:
            next(f)
            self.channels = f.read().strip().split('\n')

            for row in self.channels:
                parts = row.split('\t')

                self.channel_dict[parts[3]] = parts[2] # key = channel_name, value = channel_id
                self.channel_dict_join_date[parts[3]] = parts[1] # key = channel_name, value = join_date 

    def load_timeseries_dataset(self):
        with open('datasets/timeseries.tsv') as f:
            next(f)
            self.timeseries = f.read().strip().split('\n')


    def clear_main_window(self):
        self.c.delete('all')
        keep = [self.menubar, self.c]
        for w in self.main_window.winfo_children(): # goes through 'widgets' created insie main_window
            if w not in keep:
                w.destroy()
    
    def load_youtuber_listbox(self):
        self.youtuber_listbox = tk.Listbox(self.main_window, height = 15, selectmode='extended', font = 'Arial 15')
        self.youtuber_listbox.grid(row=0, column=0)

        for row in self.channels:
            parts = row.split('\t')
            self.youtuber_listbox.insert(tk.END, parts[3]) # put channel_name at the end, this way the biggest will be at top

    def load_categories_listbox(self):
        self.categories_listbox = tk.Listbox(self.main_window, height=15, selectmode='extended', font = 'Arial 15')
        self.categories_listbox.grid(row=0, column=0)
        categories_list = []

        for row in self.channels:
            parts = row.split('\t')
            if categories_list.count(parts[0]) == 0:
                categories_list.append(parts[0])
                self.categories_listbox.insert(tk.END, parts[0])


    def bar_menu(self):
        self.menubar = tk.Menu(self.main_window)
        line_menu = tk.Menu(self.menubar, tearoff = 0)
        pie_menu = tk.Menu(self.menubar, tearoff = 0)
        scatter_menu = tk.Menu(self.menubar, tearoff = 0)
        
        # LINE GRAPH
        self.menubar.add_cascade(label ='Line Graph', menu = line_menu)
        line_menu.add_command(label ='Channels', command = self.linegraph_channels_menu)
        line_menu.add_command(label ='Categories', command = self.linegraph_categories_menu)

        # PIE GRAPH
        self.menubar.add_cascade(label ='Pie Graph', menu = pie_menu)
        pie_menu.add_command(label ='Categories Representation', command = self.categories_piegraph)

        # SCATTER GRAPH
        self.menubar.add_cascade(label ='Scatter Graph', menu = scatter_menu)
        scatter_menu.add_command(label ='Join Date Analysis', command = self.scattergraph_channels_menu)

        self.main_window.config(menu = self.menubar)

    def linegraph_channels_menu(self):
        self.clear_main_window()
        self.load_youtuber_listbox()

        # DESCRIPTION
        self.c.create_text(20, 20, anchor='nw', text='Compare picked channels', font = ('Helvetica', 20, 'bold'), fill='black')
        
        # BUTTONS
        self.channel_menu_button = tk.Button(text = 'sub x date', command = lambda: self.channel_linegraph(5, 2, 'Subscribers', 'Time')) 
        self.channel_menu_button.grid(row=1, column=0)

        self.channel_menu_button = tk.Button(text = 'view x date', command = lambda: self.channel_linegraph(3, 2, 'Views', 'Time')) 
        self.channel_menu_button.grid(row=2, column=0)

        self.channel_menu_button = tk.Button(text = 'view x video', command = lambda: self.channel_linegraph(3, 7, 'View', 'Video')) 
        self.channel_menu_button.grid(row=3, column=0)

        self.channel_menu_button = tk.Button(text = 'sub x view', command = lambda: self.channel_linegraph(5, 3, 'Subscribers', 'View')) 
        self.channel_menu_button.grid(row=4, column=0)

    def linegraph_categories_menu(self):
        self.clear_main_window()
        self.load_categories_listbox()

        # DESCRIPTION
        self.c.create_text(20, 20, anchor='nw', text='Compare picked categories', font = ('Helvetica', 20, 'bold'), fill='black')

        # BUTTONS
        self.categories_menu_button = tk.Button(text = 'sub x date', command = lambda: self.categories_linegraph(5, 2, 'Subscribers', 'Time')) 
        self.categories_menu_button.grid(row=1, column=0)

        self.categories_menu_button = tk.Button(text = 'view x date', command = lambda: self.categories_linegraph(3, 2, 'Views', 'Time')) 
        self.categories_menu_button.grid(row=2, column=0)

        self.categories_menu_button = tk.Button(text = 'video x date', command = lambda: self.categories_linegraph(7, 2, 'Videos', 'Time')) 
        self.categories_menu_button.grid(row=3, column=0)

    def scattergraph_channels_menu(self):
        self.clear_main_window()
        self.load_youtuber_listbox()

        self.scatter_menu_button = tk.Button(text = 'sub x date', command = lambda: self.channels_scattergraph(4, 1, 'Subscribers', 'Join Date')) 
        self.scatter_menu_button.grid(row=1, column=0)




    def channel_linegraph(self, y_part_value, x_part_value, y_label_text, x_label_text):
        plt.clf()  # reset the graph (clf = clear figure aka the window) 
        selected_channels = self.youtuber_listbox.curselection()

        # curselection gives int positions, need to convert to 'channel_name'
        chosen_channels = []
        for index in selected_channels:
            chosen_channels.append(self.youtuber_listbox.get(index))
        
        # reset after any modification
        self.c.delete('deletable')
        text_x = 20
        text_y = 60
        count = -1 # start at 0, follow the same color order matplotlib uses

        for channel_name in chosen_channels:
            # need for lists because more channels can be selected in this case, resets after one's done
            y_value = []
            x_value = []

            date_labels_first_count = 0
            date_labels_listcheck = []

            for row in self.timeseries:
                parts = row.split('\t')
                
                # Check just the ones selected in the ListBox
                if self.channel_dict.get(channel_name) == parts[0]:
                    y_value.append(float(parts[y_part_value]))

                    # if time is part value, strip it
                    if x_part_value == 2:
                        x_value.append(parts[x_part_value][:10]) # also remove hour and minute, [start:stop]
                    else:
                        x_value.append(parts[x_part_value])
                       
                    # Some channels have less data than others, which creates artifacts
                    # in the graph. If the selected channels have different amounts
                    # of data, keep the first channel as the reference for all dates.
                    # Some channels can also have the same amount of data but slightly
                    # different dates, which would again create artifacts without alignment.
                    # Means, sometimes the dates aren't 100% correct for all channels in
                    # graph, but it's better than nothing.
                    if channel_name == chosen_channels[0]:
                        date_labels_first_count = len(x_value)
                        date_labels_listcheck = x_value

            if (len(x_value) == date_labels_first_count) and (x_value == date_labels_listcheck):
                plt.plot(x_value, y_value)
                plt.xticks(x_value[::35]) # [start:stop:step]
            else:
                plt.plot(y_value)


            # Same color order as matplotlib uses for drawing more graphs
            plt_color_order = ['blue', 'orange', 'green', 'red', 'purple', 'brown', 'pink', 'gray', 'olive', 'cyan']
            count = (count + 1) % len(plt_color_order)

            # chosen_channels extra INFO
            self.c.create_text(text_x, text_y, text=channel_name, font = ('Helvetica', 15, 'bold'), anchor = 'nw',
                               fill = plt_color_order[count], tags='deletable')
            self.c.create_text(text_x + 250, text_y, text=self.channel_dict[channel_name],
                               font = ('Helvetica', 15, 'bold'), anchor = 'nw', fill = plt_color_order[count], tags='deletable')

            self.c.create_text(text_x + 600, text_y, text=self.channel_dict_join_date[channel_name],
                               font = ('Helvetica', 15, 'bold'), anchor = 'nw', fill = plt_color_order[count], tags='deletable')
            text_y += 20


        plt.xlabel(x_label_text)
        plt.ylabel(y_label_text)
        plt.grid()
        plt.show()

    def categories_linegraph(self, y_part_value, x_part_value, y_label_text, x_label_text):
        plt.clf()  # reset the graph (clf = clear figure aka the window) 
        selected_categories = self.categories_listbox.curselection()

        # curselection gives int positions, need to convert to 'channel_name'
        chosen_categories = []
        for index in selected_categories:
            chosen_categories.append(self.categories_listbox.get(index))


        for category in chosen_categories: # goes channel_name in chosen_channels one by one which is nice
        # need for lists because more channels can be selected in this case, resets after one's done
            y_value = []
            x_value_dict = {}
            x_value = []
        
            for row in self.timeseries:
                parts = row.split('\t')

                if parts[1] == category:
                    if x_part_value == 2:
                        if parts[x_part_value][:10] not in x_value:
                            x_value_dict[parts[x_part_value][:10]] = 0
                    else: # NOT DONE NOT DONE
                        if parts[x_part_value][:10] not in x_value:
                            x_value.append(parts[x_part_value]) 


                    x_value_dict[parts[x_part_value][:10]] += float(parts[y_part_value])

            x_value_dict = dict(sorted(x_value_dict.items())) # sorts the items by date becuase of the inconsistent amount od data

            for key in x_value_dict:
                x_value.append(key)
                y_value.append(int(x_value_dict[key]))

            plt.plot(x_value, y_value)
            plt.xticks(x_value[::45]) # [start:stop:step]

        plt.xlabel(x_label_text)
        plt.ylabel(y_label_text)
        plt.grid()
        plt.show()
                    
    def categories_piegraph(self):
        plt.clf()  # reset the graph (clf = clear figure aka the window) 
        self.c.delete('all')
        categories_count_dict = {}
        categories_count_list = []
        categories_name_list = []

        for row in self.channels:
            parts = row.split('\t')

            if parts[0] not in categories_count_dict:
                categories_count_dict[parts[0]] = 0

        categories_count_dict['Others'] = 0 # Add Others to accomodate for low count categories in pie graph

        for row in self.channels:
            parts = row.split('\t')

            for category_name in categories_count_dict:
                if category_name == parts[0]:
                    categories_count_dict[category_name] += 1

        text_x = 20
        text_y = 60

        for category_name in categories_count_dict:
            if categories_count_dict[category_name] > 20:
                categories_name_list.append(category_name)
                categories_count_list.append(categories_count_dict[category_name])

                # Console output
                self.c.create_text(text_x, text_y, text=category_name, font = ('Helvetica', 15, 'bold'), anchor = 'nw',
                               fill = 'black', tags='deletable')

                self.c.create_text(text_x + 400, text_y, text=categories_count_dict[category_name], font = ('Helvetica', 15, 'bold'),
                                   anchor = 'nw', fill = 'green', tags='deletable')
                text_y += 20

            else:
                categories_count_dict['Others'] += categories_count_dict[category_name]

                # Console output
                self.c.create_text(text_x, text_y, text=category_name, font = ('Helvetica', 15, 'bold'), anchor = 'nw',
                               fill = 'black', tags='deletable')

                self.c.create_text(text_x + 400, text_y, text=categories_count_dict[category_name], font = ('Helvetica', 15, 'bold'),
                                   anchor = 'nw', fill = 'red', tags='deletable')

                text_y += 20

        fig = plt.gcf()             # get the existing window
        fig.set_size_inches(16 * 0.6, 9 * 0.6)
        plt.pie(categories_count_list, labels = categories_name_list, autopct='%1.1f%%')
        plt.legend(loc='upper right', bbox_to_anchor=(-0.2, 1))
        plt.show()

    def channels_scattergraph(self, y_part_value, x_part_value, y_label_text, x_label_text):
        plt.clf()  # reset the graph (clf = clear figure aka the window) 
        selected_channels = self.youtuber_listbox.curselection()

        # curselection gives int positions, need to convert to 'channel_name'
        chosen_channels = []
        for index in selected_channels:
            chosen_channels.append(self.youtuber_listbox.get(index))

        x_value = []
        y_value = []
        value_dict = {}
        for channel_name in chosen_channels:

            for row in self.channels:
                parts = row.split('\t')

                if parts[3] == channel_name:
                    value_dict[parts[x_part_value]] = parts[y_part_value]


        value_dict = dict(sorted(value_dict.items()))

        for key in value_dict:
            x_value.append(key)
            y_value.append(int(value_dict[key]))


        fig = plt.gcf()             # get the existing window
        width = max(8, min(16, len(x_value)))
        height = width * (9/16)
        fig.set_size_inches(width, height)
        plt.scatter(x_value, y_value)
        # plt.yscale('log')
        plt.xlabel(x_label_text)
        plt.ylabel(y_label_text)
        plt.grid()
        plt.tight_layout()
        plt.show()


s = Data_analyzer()
s.load_channel_dataset()
s.load_timeseries_dataset()
s.bar_menu()

s.linegraph_channels_menu()

s.main_window.mainloop()
